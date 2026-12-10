
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.database import get_db
from src.services.event_service import (
    create_event,
    get_event,
    get_all_events,
    update_event,
    delete_event,
    add_event_schedule,
)
from src.models.events import (
    EventCreate,
    EventUpdate,
    ScheduleCreate,
)

router = APIRouter(
    prefix="/events",
    tags=["Events"]
)


# CREATE EVENT
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_new_event(
    event_data: EventCreate,
    db: Session = Depends(get_db)
):
    return create_event(db, event_data)


# GET ALL EVENTS
@router.get("/")
def read_all_events(
    db: Session = Depends(get_db)
):
    return get_all_events(db)


# GET EVENT BY ID
@router.get("/{event_id}")
def read_event(
    event_id: int,
    db: Session = Depends(get_db)
):
    event = get_event(db, event_id)

    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    return event


# UPDATE EVENT
@router.put("/{event_id}")
def update_existing_event(
    event_id: int,
    event_data: EventUpdate,
    db: Session = Depends(get_db)
):
    event = update_event(db, event_id, event_data)

    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    return event


# DELETE EVENT
@router.delete("/{event_id}")
def remove_event(
    event_id: int,
    db: Session = Depends(get_db)
):
    deleted = delete_event(db, event_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    return {
        "message": "Event deleted successfully"
    }


# ADD SCHEDULE TO EVENT
@router.post(
    "/{event_id}/schedules",
    status_code=status.HTTP_201_CREATED
)
def create_event_schedule(
    event_id: int,
    schedule_data: ScheduleCreate,
    db: Session = Depends(get_db)
):
    schedule = add_event_schedule(
        db,
        event_id,
        schedule_data
    )

    if not schedule:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )

    return schedule
