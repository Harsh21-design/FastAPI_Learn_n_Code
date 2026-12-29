from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated


class Patients(BaseModel):
    name: str = Field(max_length=50)
    email: EmailStr
    age: int 
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Optional[bool] = None
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]

    #field validator used for particular custom business use case
    #for example Email validation for bank employees email only

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):

        valid_domains = ['hdfc.com','sbi.com','icici.com']
        #employee email = harsh@hdfc.com

        domain_name = value.split('@')[1]
        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain eamil address')
        return value

    # name field validator for Transformation(lower case -> Upper case)
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        # return value.upper() #full name in upper case
        return value.capitalize() #only first char

    # field validator works/operates in 2 mode : before & after
    # before : fun get before type coersion value
    # after: fun get after type coersion value
    # default mode = after
    # example on age validation (not using this time Field type)
    @field_validator('age', mode='after') 
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age must be in between 0 and 100')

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
    "age": 23,
    "email": "harsh@sbi.com",
    "weight": 45.5,
    "married": False,
    "allergies": ["dust", "pollen"],
    "contact_details": {
        "Email": "harsh21@gmail.com",
        "Phone": "8226052983",
    }
}

patient1 = Patients(**patient1_info)

insert_patient_data(patient1)
