from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, UUID, Boolean, TIMESTAMP, Column
from db.base import Base
import uuid
from sqlalchemy.sql import func

class User(Base):
    __tablename__ = "users_details"
    __table_args__ = {"schema": "masters"}

    id: Mapped[uuid.uuid4] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    user_name: Mapped[str] = mapped_column(String(255))
    password: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at = Column(
        TIMESTAMP(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )
