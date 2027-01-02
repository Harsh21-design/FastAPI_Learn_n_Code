from fastapi import FastAPI, Path, HTTPException, Query
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal
from fastapi.responses import JSONResponse
import json

app = FastAPI()

#pydantic base modal
class Patient(BaseModel):

    id: Annotated[str, Field(...,description='ID of the patient',examples=['P001'])]
    name: Annotated[str, Field(...,description='Name of the patient')]
    city: Annotated[str, Field(...,description='Living place of the patient')]
    age: Annotated[int, Field(...,gt=0,lt=100,description='Age of the patient')]
    gender: Annotated[Literal['male','female','others'], Field(...,description='Gender of the patient')]
    height: Annotated[float, Field(...,gt=0,description='Height of the patient in mtr')]
    weight: Annotated[float, Field(...,gt=0,description='Weight of the patient in kgs')]

    #calculate bmi & verdict 
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 30:
            return 'Normal'
        else:
            return 'Obese'

# Load Patient Data
def load_patients_data():
    with open("patients.json","r") as file:
        patients_data = json.load(file)

    return patients_data

# Save Patient Data
def save_patients_data(data):
    with open("patients.json","w") as file:
        json.dump(data, file)

# home page
@app.get("/")
def home():
    return {
        "message":"Welcome to our FastAPI App - Patient Management APIs System For Doctors"
    }

# about page
@app.get("/about")
def about():
    return {
        "message":"A fully funtional APIs to Manage Patient's Record."
    }

# Get all patients
@app.get("/patients")
def get_all_patients():
    all_patients = load_patients_data()
    return all_patients

# get single patients
# @app.get("/patients/{patients_id}")
# def get_single_patient(patients_id: str):
#     patients = get_all_patients()
#     if patients_id in patients:
#         return patients[patients_id]
    
#     # static json response
#     return {
#         "Error":f"Patient with ID '{patients_id}' is NOT FOUND!"
#     }

# Path Parameter
# get single patients : proper PATH validation & Custom HTTP Exception
@app.get("/patients/{patients_id}")
def get_patient(patients_id: str = Path(...,description="ID of the Patient in the Database",examples=["P001"],min_length=4,max_length=4)):
    patients = load_patients_data()
    if patients_id in patients:
        return patients[patients_id]
    
    # HTTP Error Response ->status code
    raise HTTPException(status_code=404,detail=f"Patient with ID '{patients_id}' is NOT FOUND!")
                        
# Query Parameter
# get sorted patients : Example of Query Params
@app.get("/patients_sort")
def get_sorted_patients(sort_by: str = Query(..., description="Sort on the basis of height,weight or age",examples=["age"]),order_by: str = Query('asc', description="Sort in asc or desc order" )):
    # valid sorting field in url
    valid_sorted_fields = ['weight','height','age']

    # validation rule/error handling
    if sort_by not in valid_sorted_fields:
        raise HTTPException(status_code=400,detail=f"Invalid fields select from {valid_sorted_fields}") # 400-> Bad Request
    
    if order_by not in ['asc','desc']:
        raise HTTPException(status_code=400,detail=f"Invalid order select between asc and desc")
    
    # get all patient
    patient_data = get_all_patients()

    # sort order reverse rule
    sort_order = True if order_by == 'desc' else False

    # sorting logic by sorted() func
    sorted_patient_data = sorted(
        patient_data.values(), # only dict values
        key=lambda x: x.get(sort_by,0), # dict key based rule
        reverse=sort_order # true/false
    )

    return sorted_patient_data
    
    # example endpoint for testing
    # http://127.0.0.1:8000/sort?sort_by=height&order_by=desc

# Create a new patient - post a new pateint request
@app.post('/create')
def create_patient(patient: Patient):

    # load existing data
    patients_data = load_patients_data()

    # check if already patient exists in data
    if patient.id in patients_data:
        raise HTTPException(status_code=400,detail=f"Patient with ID {patient.id} already exists") 

    # new patient in the database
    patients_data[patient.id] = patient.model_dump(exclude=[id])

    #save the patient data
    save_patients_data(patients_data)

    ## JSON Response ->status code
    return JSONResponse(
        status_code=201,
        content={
        "message": f"Patient with ID {patient.id} created successfully!"
        })