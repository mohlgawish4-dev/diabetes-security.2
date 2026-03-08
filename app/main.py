from fastapi import FastAPI, Depends
from app.database import engine
from app import models
from app.routers import auth_router
from app.auth import get_current_user, require_doctor

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router.router, prefix="/auth", tags=["auth"])

@app.get("/")
def read_root():
    return {"message": "Diabetes Security API is running!"}

@app.get("/patient/dashboard")
def patient_dashboard(current_user: dict = Depends(get_current_user)):
    return {"message": f"Welcome {current_user['sub']}", "role": current_user["role"]}

@app.get("/doctor/patients")
def doctor_patients(current_user: dict = Depends(require_doctor)):
    return {"message": f"Doctor {current_user['sub']} - Patient List"}
