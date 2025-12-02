from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from uuid import UUID, uuid4
from pydantic import BaseModel
from app.shared.domain.data.entity import Entity


class CreateConversationProps(BaseModel):
    user_account_id: UUID

class ConversationProps(CreateConversationProps, Entity):
    description: str

@dataclass
class Conversation:
    props : ConversationProps

    @staticmethod
    def from_create_conversation_props(create_conversation_props: CreateConversationProps):
        conversation_props = ConversationProps(
            user_account_id = create_conversation_props.user_account_id,
            description='',
            id=uuid4(),
            created_at=datetime.now(),
            updated_at=datetime.now(),
            deleted=False,

        )
        return Conversation(props=conversation_props)