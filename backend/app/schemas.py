from pydantic import BaseModel, Field, ConfigDict


class OwnerCreate(BaseModel):

    name: str = Field(
        min_length=1,
        max_length=120
    )

    email: str = Field(
        min_length=3,
        max_length=200
    )

    phone: str | None = None


class OwnerResponse(OwnerCreate):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )


class PetCreate(BaseModel):

    name: str = Field(
        min_length=1,
        max_length=120
    )

    species: str = Field(
        min_length=1,
        max_length=80
    )

    breed: str | None = None

    age: int | None = Field(
        default=None,
        ge=0
    )

    owner_id: int = Field(gt=0)


class PetResponse(PetCreate):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )
from datetime import datetime
from typing import Literal


class VeterinarianCreate(BaseModel):

    name: str = Field(
        min_length=1,
        max_length=120
    )

    specialization: str | None = None


class VeterinarianResponse(VeterinarianCreate):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )


class AppointmentCreate(BaseModel):

    pet_id: int = Field(gt=0)

    veterinarian_id: int = Field(gt=0)

    appointment_date: datetime

    reason: str = Field(
        min_length=1,
        max_length=500
    )


class AppointmentUpdate(BaseModel):

    appointment_date: datetime


class AppointmentResponse(AppointmentCreate):

    id: int

    status: str

    model_config = ConfigDict(
        from_attributes=True
    )


class MedicalRecordCreate(BaseModel):

    pet_id: int = Field(gt=0)

    appointment_id: int | None = None

    diagnosis: str = Field(min_length=1)

    treatment: str = Field(min_length=1)

    prescription: str | None = None


class MedicalRecordResponse(MedicalRecordCreate):

    id: int

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )