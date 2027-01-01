from sqlalchemy import (
    Integer,
    String,
    Boolean,
    DateTime,
    CheckConstraint,
    func,
    text
)

from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class User(Base):

    __tablename__ = "users"

    __table_args__ = (
        CheckConstraint(
            "role IN ('admin', 'investigator')",
            name="check_user_role"
        ),
    )

    # Primary Key
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    # User Full Name
    full_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    # Unique Email
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    # Hashed Password
    hashed_password: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # User Role
    role: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        server_default=text("'investigator'")
    )

    # Account Status
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text("true")
    )

    # Account Creation Timestamp
    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )