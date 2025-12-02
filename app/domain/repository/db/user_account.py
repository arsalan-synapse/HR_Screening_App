from abc import ABCMeta, abstractmethod
from uuid import UUID
from app.shared.repository.db.base import BaseRepository
from app.domain.data.user_account import UserAccountProps

class UserAccountRepository(BaseRepository[UserAccountProps]):
    __metaclass__ = ABCMeta

    @abstractmethod
    async def get_by_id(id: UUID) -> list:
        raise NotImplementedError("Subclass should implement this")
    