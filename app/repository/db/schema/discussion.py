from app.shared.repository.db.schema.base import Base, BaseTableMixin
from sqlalchemy.orm import mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
import sqlalchemy as sq

class Discussion(Base, BaseTableMixin):
    conversation_id =  mapped_column(UUID(as_uuid=True), sq.ForeignKey("conversation.id", ondelete="CASCADE"))
    question = mapped_column(sq.Text)
    answer = mapped_column(sq.Text)
    rating = mapped_column(sq.Integer, nullable=True)

    # conversation = relationship("conversation", foreign_keys=[conversation_id])