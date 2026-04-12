from sqlalchemy import Integer, String, DateTime, ForeignKey, Text, Enum
from sqlalchemy.orm import Mapped, relationship, mapped_column
from database import Base
from datetime import UTC, datetime
import enum

class RoleEnum(enum.Enum):
    ADMIN = "admin"
    VIEWER = "viewer"
    ANALYST = "analyst"

class StatusEnum(enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"

class User(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(80), nullable=False)
    role: Mapped[RoleEnum] = mapped_column(Enum(RoleEnum), default=RoleEnum.VIEWER)  
    status: Mapped[StatusEnum] = mapped_column(Enum(StatusEnum), default=StatusEnum.ACTIVE) 
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))  
    records = relationship("Record", back_populates="created_by")