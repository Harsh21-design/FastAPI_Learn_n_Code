# def insert_patient_data(name,age):

#     print(name)
#     print(age)

#     print("inserted patient data")

# insert_patient_data("harsh","twenty-three") # -> NO TYPE VALIDATION PRESENT

# Using Type Hint this time
# def insert_patient_data(name: str,age: int): 

#     print(name)
#     print(age)

#     print("inserted patient data")

# insert_patient_data("harsh",23) #Type Hint present but still any type can be sent ("harsh","thirty")->
# insert_patient_data("harsh","thirty") # will run this too without any error -> Type hint is only for informing dev but not so strong in prod level code to use 

# Using this time with Strong/strictly Enforced type rule(MANUAL TYPE VALIDATION)
# def insert_patient_data(name: str,age: int): 
#     if type(name) == str and type(age) == int:
#         if age < 0: 
#             raise ValueError("Age can't be negative") # performing DATA VALIDATION too
#         else:
#             print(f"name: {name}")
#             print(f"age: {age}")
#             print("inserted patient data")
#     else:
#         raise TypeError('Incorrect Data Type')

# insert_patient_data("harsh",0)

# but this is manual validation logic can not scalable for the other funtions (insert data / update data / retrieve data) so we need Pydantic validation for python

# Now this time with Pydantic (type validation example)

from email.policy import strict
from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patients(
     BaseModel):
    # name, age, weight and contact_details are -> # Required field for model
    name: str = Field(max_length=50) # custom pydantic feild data validation : name char max lenght = 50
    age: int = Field(gt=0, lt=81)  # age range btw 0 to 80year       
    # weight: float = Field(gt=0) # (weight must be greater than 0)

    weight: Annotated[float, Field(gt=0,strict=True)]#"50.5"-> 50 by type coersion it converted from str into float but when we need to strictly follow the data type: we use Field(strict=True) 

    married: Optional[bool] = None #married is optional field(default value->None or can be False) 
    allergies: Optional[List[str]] = None # List[str]: allergies validation->list with also its each item validation -> string (2LevelValidation)
    contact_details: Dict[str, str] #(2LevelValidation)
    
    #data validation examples
    # email: str -> str is python generic datatype
    email2: EmailStr # EamilStr -> pydantic custom datatypr for email validation 

    linkedIn_url: AnyUrl # validation for URLs

    # Field type also used for Meta Data for pydantic model filed with the help of Annotated typing module
    # example
    full_name: Annotated[str, Field(max_length=50, title="Full name of the patient", description="Give the patient's full name of max lenght up to 50 chars", examples=["Harsh Malviya", "Nitish Singh"])] 

    # Field also used for Defaul values
    whatsapp_number: Annotated[str,Field(default=None, description=
    'Patient provided whatsapp number')]
    
    #Field also handle type coersion behaviour of data field(overwrite)

def insert_patient_data(patient1: Patients):
    print("Patient Info:")
    print(f"name: {patient1.name}")
    print(f"age: {patient1.age} years")
    print(f"weight: {patient1.weight}kg")
    print(f"married: {patient1.married}")
    print(f"allergies: [{", ".join(patient1.allergies)}]") # when allergies is required
    # print(f"allergies: {patient1.allergies}") # when allergies is optional(default->None)
    # print("contact details:")
    for key, value in patient1.contact_details.items():
        print(f"{key}:{value}")
    
    print("email 2:",patient1.email2)
    print("patient linked URL:",patient1.linkedIn_url)

    print("Full Name of the patient:",patient1.full_name)
    print("Patient's Whatsapp Number:",patient1.whatsapp_number)
    print("Patient Data Inserted!")

def updated_patient_data(patient2: Patients):
    print(f"patient name: {patient2.name}")
    print(f"patient age: {patient2.age}")
    print("Patient Data Updated!")

patient1_info = {
    "name": "harsh",
    "age": 23,
    "weight": 45.5, 
    "married": False,
    "allergies": ["dust","pollen"],
    "contact_details": {
        "email": "harsh21@gmail.com",
        "phone": "8226052983"
    },

    "email2": "abc@gamil.com", #abcgamil.com->error
    "linkedIn_url": "https://linkedin.com/P001", #linkedin.com/P001->error

    "full_name": "Harsh Malviya",
    "whatsapp_number":"8226052983"
}
# patient2_info = {
#     "name":"harry",
#     "age":"20"    # pydantic smartly convert this str into int (type coercion) and this behavior also handled in weight input example for strictly follow one datatype
# }

patient1 = Patients(**patient1_info)
# patient2 = Patients(**patient2_info)

insert_patient_data(patient1)
# updated_patient_data(patient2)