import uuid

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Appointment(Base):
    __tablename__ = "appointments"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
    )

    patient_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("patients.id"),
        nullable=False,
    )

    doctor_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("doctors.id"),
        nullable=False,
    )

    appointment_start: Mapped[DateTime] = mapped_column(
        DateTime,
        nullable=False,
    )

    appointment_end: Mapped[DateTime] = mapped_column(
        DateTime,
        nullable=False,
    )

    patient = relationship(
        "Patient",
        back_populates="appointments",
    )

    doctor = relationship(
        "Doctor",
        back_populates="appointments",
    )