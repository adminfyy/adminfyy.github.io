from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from ..db import SessionLocal
from ..identity import user_key_dep
from ..memory import (
    add_memory,
    clear_memories,
    delete_memory,
    list_memories,
    update_memory,
)
from ..security import require_auth

router = APIRouter(
    prefix="/api/memories",
    tags=["memories"],
    dependencies=[Depends(require_auth)],
)


class MemoryIn(BaseModel):
    content: str


def _serialize_dt(value: datetime | None) -> str:
    if value is None:
        return ""
    if value.tzinfo is None:
        value = value.replace(tzinfo=timezone.utc)
    return value.isoformat().replace("+00:00", "Z")


def _to_dict(mem) -> dict:
    return {
        "id": mem.id,
        "content": mem.content,
        "source": mem.source,
        "createdAt": _serialize_dt(mem.created_at),
        "updatedAt": _serialize_dt(mem.updated_at),
    }


@router.get("")
async def get_memories(user_key: str = Depends(user_key_dep)):
    async with SessionLocal() as session:
        memories = await list_memories(session, user_key)
    return [_to_dict(m) for m in memories]


@router.post("")
async def create_memory(payload: MemoryIn, user_key: str = Depends(user_key_dep)):
    content = (payload.content or "").strip()
    if not content:
        raise HTTPException(status_code=400, detail="记忆内容不能为空。")
    async with SessionLocal() as session:
        mem = await add_memory(session, user_key, content, source="manual")
    if mem is None:
        raise HTTPException(status_code=409, detail="该记忆已存在，无需重复添加。")
    return _to_dict(mem)


@router.patch("/{mem_id}")
async def patch_memory(
    mem_id: int, payload: MemoryIn, user_key: str = Depends(user_key_dep)
):
    content = (payload.content or "").strip()
    if not content:
        raise HTTPException(status_code=400, detail="记忆内容不能为空。")
    async with SessionLocal() as session:
        mem = await update_memory(session, user_key, mem_id, content)
    if mem is None:
        raise HTTPException(status_code=404, detail="记忆不存在。")
    return _to_dict(mem)


@router.delete("/{mem_id}")
async def remove_memory(mem_id: int, user_key: str = Depends(user_key_dep)):
    async with SessionLocal() as session:
        ok = await delete_memory(session, user_key, mem_id)
    if not ok:
        raise HTTPException(status_code=404, detail="记忆不存在。")
    return {"ok": True}


@router.delete("")
async def remove_all_memories(user_key: str = Depends(user_key_dep)):
    async with SessionLocal() as session:
        await clear_memories(session, user_key)
    return {"ok": True}
