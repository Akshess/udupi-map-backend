
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, Float, Date, Time, ForeignKey, Boolean


class Base(DeclarativeBase):
    pass


class Event(Base):
    __tablename__ = "events"

    id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(String(200))
    cost: Mapped[float] = mapped_column(Float)
    description: Mapped[str] = mapped_column(String(1000))

    organizer: Mapped[str] = mapped_column(String(100))
    phone_number: Mapped[str] = mapped_column(String(15))

    email: Mapped[str] = mapped_column(String(255))
    location: Mapped[str] = mapped_column(String(255))

    start_date: Mapped[Date] = mapped_column(Date)
    end_date: Mapped[Date] = mapped_column(Date)

    schedules: Mapped[list["EventSchedule"]] = relationship(
        back_populates="event",
        cascade="all, delete-orphan"
    )


class EventSchedule(Base):
    __tablename__ = "event_schedules"

    id: Mapped[int] = mapped_column(primary_key=True)

    event_id: Mapped[int] = mapped_column(
        ForeignKey("events.id")
    )

    date: Mapped[Date] = mapped_column(Date)
    start_time: Mapped[Time | None] = mapped_column(Time, nullable=True)
    end_time: Mapped[Time | None] = mapped_column(Time, nullable=True)

    is_all_day: Mapped[bool] = mapped_column(
        Boolean, default=False
    )

    event: Mapped["Event"] = relationship(
        back_populates="schedules"
    )
