from pydantic import BaseModel, EmailStr, AnyUrl, Field, model_validator
from typing import List, Dict, Optional, Annotated


class Patients(BaseModel):
    name: str = Field(max_length=50)
    email: EmailStr
    age: int 
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Optional[bool] = None
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]

    # model validator: combines multiple/all model field for single function to perform data validation

    #exam: validate patient's age and contact detail(phone)
    # @model_validator(mode='after')
    # def validate_emergency_contact(cls, model):
    #     if model.age > 60 and 'emergency_number' not in model.contact_details:
    #         raise ValueError("Patient older than 60 must have an emergeny contact")
    #     else:
    #         return model

    #if mode=before
    @model_validator(mode='before')
    @classmethod
    def validate_emergency_number(cls, data):
        if int(data.get('age', 0)) > 60 and 'emergency_number' not in data.get('contact_details',{}):
            raise ValueError ('Patient older than 60 must have an emergency number')
        return data

        
def insert_patient_data(patient1: Patients):
    print("Patient Info:")
    print(f"name: {patient1.name}")
    print(f"age: {patient1.age} years")
    print(f"weight: {patient1.weight}kg")
    print(f"married: {patient1.married}")
    print(f"allergies: [{', '.join(patient1.allergies)}]")
    for key, value in patient1.contact_details.items():
        print(f"{key}:{value}")

    print(f"Employee email:",patient1.email)

    print("Patient Data Inserted!")

patient1_info = {
    "name": "harsh",
    "age": '23',
    "email": "harsh@sbi.com",
    "weight": 45.5,
    "married": False,
    "allergies": ["dust", "pollen"],
    "contact_details": {
        "Email": "harsh21@gmail.com",
        "Phone": "8226052983",
        # "emergency_number":"9826084510"
    }
}

patient1 = Patients(**patient1_info)

insert_patient_data(patient1)