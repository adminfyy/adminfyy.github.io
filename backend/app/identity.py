from uuid import uuid4

from fastapi import Request, Response

UID_COOKIE = "adminfyy_uid"
UID_MAX_AGE = 60 * 60 * 24 * 365  # 1 年


def _is_https(request: Request) -> bool:
    if request.url.scheme == "https":
        return True
    proto = request.headers.get("x-forwarded-proto", "")
    return proto.split(",")[0].strip() == "https"


def get_or_create_user_key(request: Request) -> tuple[str, bool]:
    """读取匿名用户标识；不存在则生成。返回 (user_key, needs_set_cookie)。"""
    existing = request.cookies.get(UID_COOKIE)
    if existing and len(existing) >= 16:
        return existing, False
    return uuid4().hex, True


def set_uid_cookie(response, request: Request, user_key: str) -> None:
    response.set_cookie(
        UID_COOKIE,
        user_key,
        max_age=UID_MAX_AGE,
        httponly=True,
        samesite="lax",
        secure=_is_https(request),
        path="/",
    )


async def user_key_dep(request: Request, response: Response) -> str:
    """FastAPI 依赖：返回当前匿名用户标识，必要时写回 cookie。"""
    user_key, needs_cookie = get_or_create_user_key(request)
    if needs_cookie:
        set_uid_cookie(response, request, user_key)
    return user_key
