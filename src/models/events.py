
import datetime

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import (
    String,
    Numeric,
    Date,
    Time,
    ForeignKey,
    Boolean,
    DateTime,
    func,
)


class Base(DeclarativeBase):
    pass


class Event(Base):
    __tablename__ = "events"

    id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(String(200))
    cost: Mapped[float] = mapped_column(Numeric(10, 2))
    description: Mapped[str] = mapped_column(String(1000))

    organizer: Mapped[str] = mapped_column(String(100))
    phone_number: Mapped[str] = mapped_column(String(15))
    email: Mapped[str] = mapped_column(String(255))
    location: Mapped[str] = mapped_column(String(255))

    start_date: Mapped[datetime.date] = mapped_column(Date)
    end_date: Mapped[datetime.date] = mapped_column(Date)

    # Event ownership
    created_by: Mapped[int | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True
    )

    # Audit timestamps
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    # Relationships
    schedules: Mapped[list["EventSchedule"]] = relationship(
        back_populates="event",
        cascade="all, delete-orphan"
    )


class EventSchedule(Base):
    __tablename__ = "event_schedules"

    id: Mapped[int] = mapped_column(primary_key=True)

    event_id: Mapped[int] = mapped_column(
        ForeignKey("events.id", ondelete="CASCADE"),
        nullable=False
    )

    date: Mapped[datetime.date] = mapped_column(Date)

    start_time: Mapped[datetime.time | None] = mapped_column(
        Time,
        nullable=True
    )

    end_time: Mapped[datetime.time | None] = mapped_column(
        Time,
        nullable=True
    )

    is_all_day: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    # Relationship back to Event
    event: Mapped["Event"] = relationship(
        back_populates="schedules"
    )
