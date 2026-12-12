from fastapi import FastAPI, HTTPException,Path,Query
from pydantic import BaseModel, Field,computed_field
from fastapi.responses import JSONResponse
from typing import Annotated,Literal, Optional
import json
app=FastAPI()

class Patient(BaseModel):
    id: Annotated[str,Field(...,description="Patient ID",example="P001")]
    name: Annotated[str,Field(...,description="Patient Name",example="John Doe")]
    city: Annotated[str,Field(...,description="City",example="New York")]
    age: Annotated[int,Field(...,gt=0,lt=150,description="Age",example=30)]
    gender: Annotated[Literal["Male", "Female"],Field(...,description="Gender",example="Male")]
    height: Annotated[float,Field(...,gt=0,description="Height in meters",example=1.75)]
    weight: Annotated[float,Field(...,gt=0,description="Weight in kilograms",example=70.0)]


    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)


    @computed_field
    @property
    def category(self) -> str:
        bmi=self.bmi
        if bmi < 18.5:
            return "Underweight"
        elif 18.5 <= bmi < 24.9:
            return "Normal weight"
        elif 25 <= bmi < 29.9:
            return "Overweight"
        else:
            return "Obesity"


class patient_update(BaseModel):
    name: Annotated[Optional[str], Field(default=None, description="Patient Name", example="John Doe")]
    city: Annotated[Optional[str], Field(default=None, description="City", example="New York")]
    age: Annotated[Optional[int], Field(default=None, gt=0, lt=150, description="Age", example=30)]
    gender: Annotated[Optional[Literal["Male", "Female"]], Field(default=None, description="Gender", example="Male")]
    height: Annotated[Optional[float], Field(default=None, gt=0, description="Height in meters", example=1.75)]
    weight: Annotated[Optional[float], Field(default=None, gt=0, description="Weight in kilograms", example=70.0)]

def load_patients():
    with open("patients.json", "r") as file:
       patients = json.load(file)
    return patients 

def save_patients(data):
    with open("patients.json", "w") as file:
        json.dump(data, file)
@app.get("/")
def hello():
    return {"message": "Patient Management System API"}

@app.get("/about")
def about():
    return {"message": "This is a FastAPI application for managing patient records."}

@app.get("/view")
def view():
    data = load_patients()
    return data

@app.get('/view/{patient_id}')
def view_patient(patient_id: str=Path(...,description="ID of patient",examples="P001")):
    data = load_patients()
    if patient_id in data:
        return data[patient_id]
        
    raise(HTTPException(status_code=404, detail="Patient not found"))

@app.get("/sort")
def sort_patients(sort_by:str=Query(...,description="Field to sort by"),order:str=Query("ascending",description="Sort order, ascending or descending")):
    
    if sort_by not in ["height", "weight", "bmi"] or order not in ["ascending", "descending"]:
        raise HTTPException(status_code=400, detail="Invalid sort field or order")

    data=load_patients()
    
    sorted_data = sorted(data.values(),key=lambda x:x.get(sort_by,0),reverse=(order=="descending"))
    return sorted_data

@app.post("/add")
def add_patient(patient: Patient):
    data = load_patients()
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient ID already exists")
    data[patient.id] = patient.model_dump(exclude=["id"])
    
    save_patients(data)
    
    return JSONResponse(status_code=201, content={"message": "Patient added successfully"})

@app.put("/edit/{patient_id}")
def edit_patient(patient_id: str = Path(..., description="ID of patient", examples=["P001"]), patient_update: patient_update = None):
    data = load_patients()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    existing = data[patient_id]
    update_fields = patient_update.model_dump(exclude_unset=True)

    for key, value in update_fields.items():
        existing[key] = value

    existing['id'] = patient_id
    patient_pydantic = Patient(**existing)
    data[patient_id] = patient_pydantic.model_dump(exclude={"id"})

    save_patients(data)
    return JSONResponse(status_code=200, content={"message": "Patient updated successfully"})
   
    