from pydantic import BaseModel, EmailStr, Field, computed_field
from typing import List, Dict, Optional, Annotated


class Patients(BaseModel):
    name: str = Field(max_length=50)
    email: EmailStr
    age: int 
    weight: Annotated[float, Field(gt=0, strict=True)]
    height: Annotated[float, Field(gt=0, strict=True)]
    # married: Optional[bool] = None
    # allergies: Optional[List[str]] = None
    # contact_details: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
        
def inserted_patient_data(patient1: Patients):
    print("Patient Info:")
    print(f"name: {patient1.name}")
    print(f"age: {patient1.age} years")
    print(f"weight: {patient1.weight} kgs")
    print(f"height: {patient1.height} mtr")

def update_patient_data(patient1: Patients):
    print(f"BMI of patient: {patient1.bmi}")
    print("Patient Info Updated!")

patient1_info = {
    "name": "harsh",
    "age": '23',
    "email": "harsh@sbi.com",
    "weight": 45.5, #kg
    "height": 1.5 #mtr
}

patient1 = Patients(**patient1_info)

inserted_patient_data(patient1)
update_patient_data(patient1)