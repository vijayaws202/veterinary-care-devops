from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import text

from .database import Base, engine, get_db
from . import models, schemas


# @asynccontextmanager
# async def lifespan(app: FastAPI):

#     Base.metadata.create_all(bind=engine)

#     yield
@asynccontextmanager
async def lifespan(app: FastAPI):

    yield


app = FastAPI(
    title="Veterinary Care Management API",
    description="Veterinary Management Platform",
    version="1.0.0",
    lifespan=lifespan
)

from prometheus_fastapi_instrumentator import Instrumentator
Instrumentator().instrument(app).expose(app)

@app.get("/healthz")
def health():

    return {
        "status": "healthy",
        "service": "veterinary-api"
    }


@app.get("/readyz")
def readiness(db: Session = Depends(get_db)):

    db.execute(text("SELECT 1"))

    return {
        "status": "ready"
    }


# OWNER MANAGEMENT

@app.post(
    "/api/owners",
    response_model=schemas.OwnerResponse,
    status_code=201
)
def create_owner(
    owner: schemas.OwnerCreate,
    db: Session = Depends(get_db)
):

    new_owner = models.Owner(
        **owner.model_dump()
    )

    db.add(new_owner)

    try:
        db.commit()

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Owner email already exists"
        )

    db.refresh(new_owner)

    return new_owner


@app.get(
    "/api/owners",
    response_model=list[schemas.OwnerResponse]
)
def get_owners(
    db: Session = Depends(get_db)
):

    return db.query(models.Owner).all()


# PET MANAGEMENT

@app.post(
    "/api/pets",
    response_model=schemas.PetResponse,
    status_code=201
)
def create_pet(
    pet: schemas.PetCreate,
    db: Session = Depends(get_db)
):

    owner = db.query(models.Owner).filter(
        models.Owner.id == pet.owner_id
    ).first()

    if not owner:

        raise HTTPException(
            status_code=404,
            detail="Owner not found"
        )

    new_pet = models.Pet(
        **pet.model_dump()
    )

    db.add(new_pet)

    db.commit()

    db.refresh(new_pet)

    return new_pet


@app.get(
    "/api/pets",
    response_model=list[schemas.PetResponse]
)
def get_pets(
    db: Session = Depends(get_db)
):

    return db.query(models.Pet).all()
@app.post(
    "/api/veterinarians",
    response_model=schemas.VeterinarianResponse,
    status_code=201
)
def create_veterinarian(
    veterinarian: schemas.VeterinarianCreate,
    db: Session = Depends(get_db)
):

    new_vet = models.Veterinarian(
        **veterinarian.model_dump()
    )

    db.add(new_vet)

    db.commit()

    db.refresh(new_vet)

    return new_vet


@app.get(
    "/api/veterinarians",
    response_model=list[schemas.VeterinarianResponse]
)
def get_veterinarians(
    db: Session = Depends(get_db)
):

    return db.query(
        models.Veterinarian
    ).all()
@app.post(
    "/api/appointments",
    response_model=schemas.AppointmentResponse,
    status_code=201
)
def create_appointment(
    appointment: schemas.AppointmentCreate,
    db: Session = Depends(get_db)
):

    if appointment.appointment_date.utcoffset() is None:
        raise HTTPException(
            status_code=422,
            detail="Appointment date must include a timezone"
        )

    pet = db.get(
        models.Pet,
        appointment.pet_id
    )

    if not pet:
        raise HTTPException(
            status_code=404,
            detail="Pet not found"
        )

    veterinarian = db.get(
        models.Veterinarian,
        appointment.veterinarian_id
    )

    if not veterinarian:
        raise HTTPException(
            status_code=404,
            detail="Veterinarian not found"
        )

    new_appointment = models.Appointment(
        **appointment.model_dump(),
        status="scheduled"
    )

    db.add(new_appointment)

    db.commit()

    db.refresh(new_appointment)

    return new_appointment
@app.get(
    "/api/appointments",
    response_model=list[schemas.AppointmentResponse]
)
def get_appointments(
    db: Session = Depends(get_db)
):

    return db.query(
        models.Appointment
    ).order_by(
        models.Appointment.appointment_date
    ).all()
@app.put(
    "/api/appointments/{appointment_id}",
    response_model=schemas.AppointmentResponse
)
def reschedule_appointment(
    appointment_id: int,
    update: schemas.AppointmentUpdate,
    db: Session = Depends(get_db)
):

    appointment = db.get(
        models.Appointment,
        appointment_id
    )

    if not appointment:
        raise HTTPException(
            status_code=404,
            detail="Appointment not found"
        )

    if appointment.status != "scheduled":
        raise HTTPException(
            status_code=409,
            detail="Only scheduled appointments can be rescheduled"
        )

    if update.appointment_date.utcoffset() is None:
        raise HTTPException(
            status_code=422,
            detail="Appointment date must include a timezone"
        )

    appointment.appointment_date = update.appointment_date

    db.commit()

    db.refresh(appointment)

    return appointment
@app.patch(
    "/api/appointments/{appointment_id}/cancel"
)
def cancel_appointment(
    appointment_id: int,
    db: Session = Depends(get_db)
):

    appointment = db.get(
        models.Appointment,
        appointment_id
    )

    if not appointment:
        raise HTTPException(
            status_code=404,
            detail="Appointment not found"
        )

    if appointment.status != "scheduled":
        raise HTTPException(
            status_code=409,
            detail="Only scheduled appointments can be cancelled"
        )

    appointment.status = "cancelled"

    db.commit()

    return {
        "message": "Appointment cancelled successfully",
        "appointment_id": appointment_id
    }
@app.post(
    "/api/medical-records",
    response_model=schemas.MedicalRecordResponse,
    status_code=201
)
def create_medical_record(
    record: schemas.MedicalRecordCreate,
    db: Session = Depends(get_db)
):

    pet = db.get(
        models.Pet,
        record.pet_id
    )

    if not pet:
        raise HTTPException(
            status_code=404,
            detail="Pet not found"
        )

    if record.appointment_id is not None:

        appointment = db.get(
            models.Appointment,
            record.appointment_id
        )

        if not appointment:
            raise HTTPException(
                status_code=404,
                detail="Appointment not found"
            )

        if appointment.pet_id != record.pet_id:
            raise HTTPException(
                status_code=422,
                detail="Appointment does not belong to this pet"
            )

    new_record = models.MedicalRecord(
        **record.model_dump()
    )

    db.add(new_record)

    db.commit()

    db.refresh(new_record)

    return new_record


@app.get(
    "/api/medical-records",
    response_model=list[schemas.MedicalRecordResponse]
)
def get_medical_records(
    db: Session = Depends(get_db)
):

    return db.query(
        models.MedicalRecord
    ).order_by(
        models.MedicalRecord.created_at.desc()
    ).all()