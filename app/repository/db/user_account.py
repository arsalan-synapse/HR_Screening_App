from uuid import UUID

from app.shared.repository.db.base import BaseDBRepository
from app.domain.data.user_account import UserAccountProps
from app.repository.db.schema.user_account import UserAccount
from app.domain.repository.db.user_account import UserAccountRepository

from typing import Type

class UserAccountDBRepository(
    BaseDBRepository[UserAccountProps, UserAccount], UserAccountRepository
):
    @property
    def _table(self) -> Type[UserAccount]:
        return UserAccount

    @property
    def _entity(self) -> Type[UserAccountProps]:
        return UserAccountProps

    async def get_by_device_id(self, device_id: UUID):
        async with self._db_session() as session:
            query = self.select().where(self._table.device_id == device_id)
            result = await session.execute(query)
            obj = result.scalars().first()
            if obj is None:
                return None
            return obj
