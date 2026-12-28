from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey
)

from sqlalchemy.orm import relationship

from .database import Base

from datetime import datetime, timezone
from sqlalchemy import DateTime, Text


class Owner(Base):

    __tablename__ = "owners"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(120),
        nullable=False
    )

    email = Column(
        String(200),
        unique=True,
        nullable=False
    )

    phone = Column(
        String(20),
        nullable=True
    )

    pets = relationship(
        "Pet",
        back_populates="owner"
    )


class Pet(Base):

    __tablename__ = "pets"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(120),
        nullable=False
    )

    species = Column(
        String(80),
        nullable=False
    )

    breed = Column(
        String(100),
        nullable=True
    )

    age = Column(
        Integer,
        nullable=True
    )

    owner_id = Column(
        Integer,
        ForeignKey("owners.id"),
        nullable=False
    )

    owner = relationship(
        "Owner",
        back_populates="pets"
    )
class Veterinarian(Base):

    __tablename__ = "veterinarians"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(120),
        nullable=False
    )

    specialization = Column(
        String(120),
        nullable=True
    )


class Appointment(Base):

    __tablename__ = "appointments"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    pet_id = Column(
        Integer,
        ForeignKey("pets.id"),
        nullable=False
    )

    veterinarian_id = Column(
        Integer,
        ForeignKey("veterinarians.id"),
        nullable=False
    )

    appointment_date = Column(
        DateTime(timezone=True),
        nullable=False
    )

    reason = Column(
        String(500),
        nullable=False
    )

    status = Column(
        String(30),
        nullable=False,
        default="scheduled"
    )

    pet = relationship("Pet")

    veterinarian = relationship("Veterinarian")


class MedicalRecord(Base):

    __tablename__ = "medical_records"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    pet_id = Column(
        Integer,
        ForeignKey("pets.id"),
        nullable=False
    )

    appointment_id = Column(
        Integer,
        ForeignKey("appointments.id"),
        nullable=True
    )

    diagnosis = Column(
        Text,
        nullable=False
    )

    treatment = Column(
        Text,
        nullable=False
    )

    prescription = Column(
        Text,
        nullable=True
    )

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    pet = relationship("Pet")

    appointment = relationship("Appointment")    