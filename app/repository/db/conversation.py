from uuid import UUID

from app.shared.repository.db.base import BaseDBRepository
from app.domain.data.conversation import ConversationProps
from app.repository.db.schema.conversation import Conversation
from app.domain.repository.db.conversation import ConversationRepository

from typing import Type

class ConversationDBRepository(BaseDBRepository[ConversationProps, Conversation], ConversationRepository):
    @property
    def _table(self) -> Type[Conversation]:
        return Conversation

    @property
    def _entity(self) -> Type[ConversationProps]:
        return ConversationProps
    
    async def get_by_user_id(self, user_id: UUID):
        async with self._db_session() as session:
            query = self.select().where(self._table.user_account_id == user_id)
            result = await session.execute(query)
            obj = result.scalars().first()
            if obj is None:
                return None
            return obj