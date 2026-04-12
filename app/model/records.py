from sqlalchemy import Integer, String, DateTime, Float, Text, ForeignKey, Boolean, Enum
from sqlalchemy.orm import Mapped, relationship, mapped_column
from database import Base
from datetime import UTC, datetime
import enum

class RecordType(enum.Enum):
    INCOME = "income"
    EXPENSE = "expense"

class Record(Base):
    __tablename__ = "records"
    id: Mapped[int] = mapped_column(primary_key=True)
    amount: Mapped[float] = mapped_column(Float)
    category: Mapped[str] = mapped_column(String(255))
    note: Mapped[str] = mapped_column(Text)
    date: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    record_type: Mapped[RecordType] = mapped_column(Enum(RecordType), default=RecordType.EXPENSE)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    created_by = relationship("User", back_populates="records")  
    created_by_id = mapped_column(Integer(), ForeignKey('users.id'))
    is_deleted: Mapped[bool] = mapped_column(Boolean(), default=False)