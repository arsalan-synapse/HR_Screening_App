from uuid import UUID

from app.shared.repository.db.base import BaseDBRepository
from app.domain.data.discussion import DiscussionProps
from app.repository.db.schema.discussion import Discussion
from app.domain.repository.db.discussion import DiscussionRepository

from typing import Type

class DiscussionDBRepository(BaseDBRepository[DiscussionProps, Discussion], DiscussionRepository):
    @property
    def _table(self) -> Type[Discussion]:
        return Discussion

    @property
    def _entity(self) -> Type[DiscussionProps]:
        return DiscussionProps
    
    async def get_by_conversation_id(self, conversation_id: UUID):
        async with self._db_session() as session:
            query = self.select().where(self._table.conversation_id == conversation_id)
            result = await session.execute(query)
            obj = result.scalars().first()
            if obj is None:
                return None
            return obj