from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Float, Integer, Date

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
    date: Mapped[Date] = mapped_column(Date)
    email: Mapped[str] = mapped_column(String(255))
    location: Mapped[str] = mapped_column(String(255))