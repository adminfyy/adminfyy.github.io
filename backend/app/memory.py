import json
import logging

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from .config import settings
from .llm import LLMError, complete
from .models import Memory, utcnow

log = logging.getLogger(__name__)

EXTRACT_PROMPT = (
    "你是一个记忆提取器。请阅读下面的用户与助手对话，判断用户是否明确表达了"
    "值得跨会话长期记住的个人偏好、身份信息、习惯或事实。\n"
    "规则：\n"
    "1. 只提取用户明确陈述的内容，不要推断、不要总结对话主题、不要记录助手说的话。\n"
    "2. 例如“我喜欢简洁的回答”“我是前端工程师”“我叫张三”可提取；"
    "“今天天气怎么样”这类无信息的不提取。\n"
    "3. 不确定是否值得记住时，不要提取。\n"
    '4. 只输出 JSON 数组，每个元素是一条简短的记忆字符串，例如 ["用户喜欢简洁的回答"]；'
    "没有可提取的就输出 []。\n"
    "5. 不要输出任何 JSON 以外的文字。"
)


async def list_memories(session: AsyncSession, user_key: str) -> list[Memory]:
    result = await session.execute(
        select(Memory)
        .where(Memory.user_key == user_key)
        .order_by(Memory.id.desc())
    )
    return list(result.scalars())


def _is_duplicate(existing_contents: list[str], new_content: str) -> bool:
    nc = new_content.strip().lower()
    if not nc:
        return True
    for c in existing_contents:
        ec = (c or "").strip().lower()
        if not ec:
            continue
        if nc == ec or nc in ec or ec in nc:
            return True
    return False


async def add_memory(
    session: AsyncSession, user_key: str, content: str, source: str = "manual"
) -> Memory | None:
    content = (content or "").strip()
    if not content:
        return None
    existing = await list_memories(session, user_key)
    if _is_duplicate([m.content for m in existing], content):
        return None
    mem = Memory(user_key=user_key, content=content, source=source)
    session.add(mem)
    await session.commit()
    await session.refresh(mem)
    return mem


async def update_memory(
    session: AsyncSession, user_key: str, mem_id: int, content: str
) -> Memory | None:
    result = await session.execute(
        select(Memory).where(Memory.id == mem_id, Memory.user_key == user_key)
    )
    mem = result.scalar_one_or_none()
    if mem is None:
        return None
    mem.content = (content or "").strip()
    mem.updated_at = utcnow()
    await session.commit()
    await session.refresh(mem)
    return mem


async def delete_memory(session: AsyncSession, user_key: str, mem_id: int) -> bool:
    result = await session.execute(
        delete(Memory).where(Memory.id == mem_id, Memory.user_key == user_key)
    )
    await session.commit()
    return bool(result.rowcount)


async def clear_memories(session: AsyncSession, user_key: str) -> None:
    await session.execute(delete(Memory).where(Memory.user_key == user_key))
    await session.commit()


def _parse_memories(text: str) -> list[str]:
    text = (text or "").strip()
    if text.startswith("```"):
        text = text.strip("`")
        lines = text.splitlines()
        if lines and lines[0].strip().lower() == "json":
            lines = lines[1:]
        text = "\n".join(lines)
    start = text.find("[")
    end = text.rfind("]")
    if start == -1 or end == -1 or end < start:
        return []
    try:
        data = json.loads(text[start : end + 1])
    except json.JSONDecodeError:
        return []
    if not isinstance(data, list):
        return []
    result: list[str] = []
    for item in data:
        if isinstance(item, str):
            s = item.strip()
            if s:
                result.append(s)
        elif isinstance(item, dict):
            s = str(item.get("content") or "").strip()
            if s:
                result.append(s)
    return result


async def extract_and_store(
    session_factory: async_sessionmaker,
    user_key: str,
    user_text: str,
    assistant_text: str,
) -> None:
    """后台异步提取本轮对话中的长期记忆并写入。失败静默，不影响主流程。"""
    if not settings.memory_auto_extract:
        return
    if not user_text or not assistant_text:
        return
    messages = [
        {"role": "system", "content": EXTRACT_PROMPT},
        {"role": "user", "content": f"用户：{user_text}\n\n助手：{assistant_text}"},
    ]
    try:
        text = await complete(messages)
    except LLMError as exc:
        log.warning("memory extract LLM error: %s", exc)
        return
    except Exception as exc:  # noqa: BLE001
        log.warning("memory extract failed: %s", exc)
        return

    items = _parse_memories(text)
    if not items:
        return
    try:
        async with session_factory() as session:
            for item in items:
                await add_memory(session, user_key, item, source="auto")
    except Exception as exc:  # noqa: BLE001
        log.warning("memory store failed: %s", exc)
