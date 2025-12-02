from __future__ import annotations

from app.shared.domain.data.entity import Entity
from dataclasses import dataclass
from datetime import datetime
from pydantic import BaseModel
from uuid import uuid4

class CreateUserAccountProps(BaseModel):
    device_id : str

class UserAccountProps(CreateUserAccountProps, Entity):
    email: str
    password : str

@dataclass
class UserAccount:
    props: UserAccountProps

    @staticmethod
    def from_create_user_account_props(create_user_account_props: CreateUserAccountProps)-> UserAccount:
        user_account_props = UserAccountProps(
            device_id = create_user_account_props.device_id,
            email='',
            password='',
            created_at=datetime.now(),
            updated_at=datetime.now(),
            id=uuid4(),
            deleted=False,
        )
        return UserAccount(props=user_account_props)


