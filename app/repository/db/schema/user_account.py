from app.shared.repository.db.schema.base import Base, BaseTableMixin
from sqlalchemy.orm import mapped_column, relationship
import sqlalchemy as sq

class UserAccount(Base, BaseTableMixin):
    email =  mapped_column(sq.String(50), nullable=True)
    password = mapped_column(sq.String(50), nullable=True)
    device_id = mapped_column(sq.String(50), nullable=True)

    conversations = relationship("Conversation", backref="useraccount")