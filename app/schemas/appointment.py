from datetime import datetime

from pydantic import BaseModel, model_validator


class AppointmentBase(BaseModel):
    patient_id: str
    doctor_id: str
    appointment_start: datetime
    appointment_end: datetime

    @model_validator(mode="after")
    def validate_time_range(self):
        if self.appointment_end <= self.appointment_start:
            raise ValueError(
                "appointment_end must be after appointment_start"
            )
        return self


class AppointmentCreate(AppointmentBase):
    pass


class AppointmentResponse(AppointmentBase):
    id: str

    model_config = {
        "from_attributes": True,
    }