from app.shared.repository.db.schema.base import Base, BaseTableMixin
from sqlalchemy.orm import mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID
import sqlalchemy as sq

class Conversation(Base, BaseTableMixin):
    user_account_id =  mapped_column(UUID(as_uuid=True), sq.ForeignKey("useraccount.id", ondelete="CASCADE"))
    description = mapped_column(sq.String(255), nullable=True)

    discussions = relationship("Discussion", backref="conversation")