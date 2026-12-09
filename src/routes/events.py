
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import select

from src.models.event import Event, EventSchedule
from src.schemas.event import EventCreate, EventUpdate, ScheduleCreate


def create_event(db: Session, event_data: EventCreate):

    event_dict = event_data.model_dump(exclude={"schedules"})

    event = Event(**event_dict)

    # Add event schedules
    for schedule_data in event_data.schedules:
        schedule = EventSchedule(
            **schedule_data.model_dump()
        )
        event.schedules.append(schedule)

    db.add(event)
    db.commit()

    db.refresh(event)

    return event


def get_event(db: Session, event_id: int):

    stmt = (
        select(Event)
        .options(selectinload(Event.schedules))
        .where(Event.id == event_id)
    )

    return db.scalar(stmt)


def get_all_events(db: Session):

    stmt = (
        select(Event)
        .options(selectinload(Event.schedules))
        .order_by(Event.start_date)
    )

    return db.scalars(stmt).all()


def update_event(
    db: Session,
    event_id: int,
    event_data: EventUpdate
):

    event = get_event(db, event_id)

    if not event:
        return None

    update_data = event_data.model_dump(
        exclude_unset=True,
        exclude={"schedules"}
    )

    for key, value in update_data.items():
        setattr(event, key, value)

    db.commit()
    db.refresh(event)

    return event


def delete_event(db: Session, event_id: int):

    event = db.get(Event, event_id)

    if not event:
        return False

    db.delete(event)
    db.commit()

    return True


def add_event_schedule(
    db: Session,
    event_id: int,
    schedule_data: ScheduleCreate
):

    event = db.get(Event, event_id)

    if not event:
        return None

    schedule = EventSchedule(
        event_id=event_id,
        **schedule_data.model_dump()
    )

    db.add(schedule)
    db.commit()
    db.refresh(schedule)

    return schedule
