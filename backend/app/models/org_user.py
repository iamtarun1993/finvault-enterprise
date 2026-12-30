
from app.db.base import Base
import uuid
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import UUID, ForeignKey, PrimaryKeyConstraint
from .org import Org
from .user import User
from .role import Role

class OrgUser(Base):
    __tablename__ = "org_users"

    org_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid = True),
        ForeignKey(Org.id, ondelete="CASCADE"),
        nullable=False
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey(User.id,  ondelete="CASCADE"),
        nullable=False
    )

    role_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey(Role.id)
    )

    __table_args__ = (
        PrimaryKeyConstraint("org_id", "user_id", name="pk_org_user"),
    )