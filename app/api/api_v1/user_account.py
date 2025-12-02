from app.domain.usecase.create_user_account import create_user_account_usecase
from app.container import Container
from dependency_injector.wiring import inject, Provide
from fastapi import APIRouter, Depends

from app.repository.db.user_account import UserAccountDBRepository

from typing import Optional

router = APIRouter()

@router.post("/")
@inject
async def create_user_account(
    device_id: str,
    user_account_repo: UserAccountDBRepository = Depends(
        Provide[Container.user_account_db_repository]
    )

):
    user_account_props = await create_user_account_usecase(device_id, user_account_repo)
    # print(user_account_props);exit()
    return user_account_props