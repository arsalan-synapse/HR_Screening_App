from abc import ABCMeta, abstractmethod
from uuid import UUID


class DiscussionRepository():
    __metaclass__ = ABCMeta

    @abstractmethod
    async def get_by_conversation_id(conversation_id: UUID) -> list:
        raise NotImplementedError("Subclass should implement this")
    