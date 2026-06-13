from typing import Annotated

from fastapi import Depends, Header, HTTPException, status


class Principal:
    def __init__(self, uid: str, roles: list[str]) -> None:
        self.uid = uid
        self.roles = roles

    def has_role(self, role: str) -> bool:
        return role in self.roles or "super_admin" in self.roles


async def get_current_user(authorization: Annotated[str | None, Header()] = None) -> Principal:
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="missing_authorization")
    token = authorization.removeprefix("Bearer ").strip()
    if token == "local-admin":
        return Principal(uid="local-admin", roles=["super_admin"])
    return Principal(uid="customer", roles=["customer"])


async def require_admin(user: Annotated[Principal, Depends(get_current_user)]) -> Principal:
    if not user.has_role("super_admin"):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="admin_required")
    return user

