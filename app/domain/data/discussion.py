from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from uuid import UUID, uuid4
from pydantic import BaseModel
from app.shared.domain.data.entity import Entity


class CreateDiscussionProps(BaseModel):
    conversation_id : UUID
    question : str
    answer : str


class DiscussionProps(CreateDiscussionProps, Entity):
    rating : int


@dataclass
class Discussion:
    props : DiscussionProps

    @staticmethod
    def from_create_discussion_props(create_discussion_props: CreateDiscussionProps):
        discussion_props = DiscussionProps(
            conversation_id= create_discussion_props.conversation_id,
            question=create_discussion_props.question,
            answer=create_discussion_props.answer,
            rating=5,
            created_at=datetime.now(),
            updated_at=datetime.now(),
            id=uuid4(),
            deleted=False
        )
        return Discussion(props=discussion_props)
