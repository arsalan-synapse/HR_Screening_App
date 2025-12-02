from abc import ABCMeta, abstractmethod
from uuid import UUID


class ConversationRepository():
    __metaclass__ = ABCMeta

    @abstractmethod
    async def get_by_user_id(user_id: UUID) -> list:
        raise NotImplementedError("Subclass should implement this")
    