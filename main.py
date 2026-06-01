from fastapi import FastAPI, HTTPException, Header, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import db

app = FastAPI(title="MedSertificate API", version="1.1.0")

# Enable CORS for Svelte dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request Models
class LoginRequest(BaseModel):
    username: str
    password: str

class CertificateCreateRequest(BaseModel):
    patient_name: str
    diagnosis: str
    start_date: str
    end_date: str
    notes: Optional[str] = ""

class HospitalCreateRequest(BaseModel):
    name: str
    address: str

class DoctorCreateRequest(BaseModel):
    hospital_id: str
    name: str
    specialty: str
    username: str
    password: str

# Dependencies
def get_current_doctor(authorization: Optional[str] = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Tizimga kirmagansiz (Token mavjud emas)")
    
    doctor_id = authorization.split(" ")[1]
    doctor = db.get_doctor(doctor_id)
    if not doctor:
        raise HTTPException(status_code=401, detail="Yaroqsiz foydalanuvchi ma'lumotlari")
    return doctor

def get_current_admin(authorization: Optional[str] = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Tizimga kirmagansiz (Admin token mavjud emas)")
    
    token = authorization.split(" ")[1]
    if token != "admin-token":
        raise HTTPException(status_code=401, detail="Admin huquqlari mavjud emas")
    return {"username": "admin"}

@app.post("/api/auth/login")
async def login(req: LoginRequest):
    # Check Admin first
    admin = db.get_admin_by_username(req.username)
    if admin and admin["password"] == req.password:
        return {
            "token": "admin-token",
            "role": "admin",
            "admin": {
                "username": admin["username"]
            }
        }

    # Check Doctor
    doctor = db.get_doctor_by_username(req.username)
    if not doctor or doctor["password"] != req.password:
        raise HTTPException(status_code=400, detail="Foydalanuvchi nomi yoki parol noto'g'ri")
    
    hospital = db.get_hospital(doctor["hospital_id"])
    return {
        "token": doctor["id"],
        "role": "doctor",
        "doctor": {
            "id": doctor["id"],
            "name": doctor["name"],
            "specialty": doctor["specialty"],
            "username": doctor["username"]
        },
        "hospital": hospital
    }

# --- Doctor Endpoints ---

@app.post("/api/certificates")
async def create_new_certificate(req: CertificateCreateRequest, current_doctor: dict = Depends(get_current_doctor)):
    new_cert = db.create_certificate(
        doctor_id=current_doctor["id"],
        hospital_id=current_doctor["hospital_id"],
        patient_name=req.patient_name,
        diagnosis=req.diagnosis,
        start_date=req.start_date,
        end_date=req.end_date,
        notes=req.notes
    )
    
    hospital = db.get_hospital(current_doctor["hospital_id"])
    return {
        "success": True,
        "certificate": {
            **new_cert,
            "doctor_name": current_doctor["name"],
            "doctor_specialty": current_doctor["specialty"],
            "hospital_name": hospital["name"] if hospital else "Noma'lum shifoxona"
        }
    }

@app.get("/api/certificates")
async def list_certificates(current_doctor: dict = Depends(get_current_doctor)):
    all_certs = db.get_certificates()
    doctor_certs = []
    hospital = db.get_hospital(current_doctor["hospital_id"])
    
    for c in all_certs:
        if c["doctor_id"] == current_doctor["id"]:
            doctor_certs.append({
                **c,
                "doctor_name": current_doctor["name"],
                "doctor_specialty": current_doctor["specialty"],
                "hospital_name": hospital["name"] if hospital else "Noma'lum shifoxona"
            })
            
    doctor_certs.sort(key=lambda x: x.get("created_at", ""), reverse=True)
    return doctor_certs

# --- Admin Endpoints ---

# Hospitals management
@app.get("/api/admin/hospitals")
async def admin_list_hospitals(admin: dict = Depends(get_current_admin)):
    return db.get_hospitals()

@app.post("/api/admin/hospitals")
async def admin_create_hospital(req: HospitalCreateRequest, admin: dict = Depends(get_current_admin)):
    if not req.name.strip() or not req.address.strip():
        raise HTTPException(status_code=400, detail="Nomlanishi va manzil maydonlari bo'sh bo'lishi mumkin emas")
    new_hosp = db.create_hospital(req.name.strip(), req.address.strip())
    return {"success": True, "hospital": new_hosp}

@app.delete("/api/admin/hospitals/{hospital_id}")
async def admin_delete_hospital(hospital_id: str, admin: dict = Depends(get_current_admin)):
    success = db.delete_hospital(hospital_id)
    if not success:
        raise HTTPException(status_code=404, detail="Shifoxona topilmadi")
    return {"success": True, "detail": "Shifoxona va unga tegishli barcha shifokorlar o'chirildi"}

# Doctors management
@app.get("/api/admin/doctors")
async def admin_list_doctors(admin: dict = Depends(get_current_admin)):
    doctors = db.get_doctors()
    hospitals = db.get_hospitals()
    hosp_map = {h["id"]: h["name"] for h in hospitals}
    
    result = []
    for d in doctors:
        result.append({
            **d,
            "hospital_name": hosp_map.get(d["hospital_id"], "Noma'lum shifoxona")
        })
    return result

@app.post("/api/admin/doctors")
async def admin_create_doctor(req: DoctorCreateRequest, admin: dict = Depends(get_current_admin)):
    # Validate hospital
    hospital = db.get_hospital(req.hospital_id)
    if not hospital:
        raise HTTPException(status_code=404, detail="Tanlangan shifoxona topilmadi")
        
    # Validate username uniqueness
    existing_doc = db.get_doctor_by_username(req.username)
    existing_admin = db.get_admin_by_username(req.username)
    if existing_doc or existing_admin:
        raise HTTPException(status_code=400, detail="Ushbu foydalanuvchi nomi tizimda band")
        
    if not req.name.strip() or not req.username.strip() or not req.password.strip():
        raise HTTPException(status_code=400, detail="Majburiy maydonlarni to'ldiring")
        
    new_doc = db.create_doctor(
        hospital_id=req.hospital_id,
        name=req.name.strip(),
        specialty=req.specialty.strip() or "Terapevt",
        username=req.username.strip(),
        password=req.password
    )
    return {"success": True, "doctor": new_doc}

@app.delete("/api/admin/doctors/{doctor_id}")
async def admin_delete_doctor(doctor_id: str, admin: dict = Depends(get_current_admin)):
    success = db.delete_doctor(doctor_id)
    if not success:
        raise HTTPException(status_code=404, detail="Shifokor topilmadi")
    return {"success": True, "detail": "Shifokor tizimdan o'chirildi"}

# Public verification endpoint (No auth required)
@app.get("/api/certificates/{certificate_id}")
async def verify_certificate(certificate_id: str):
    cert = db.get_certificate(certificate_id)
    if not cert:
        raise HTTPException(status_code=404, detail="Ma'lumotnoma topilmadi yoki haqiqiy emas")
    
    doctor = db.get_doctor(cert["doctor_id"])
    hospital = db.get_hospital(cert["hospital_id"])
    
    return {
        "valid": True,
        "certificate": cert,
        "doctor": {
            "name": doctor["name"] if doctor else "Noma'lum shifokor",
            "specialty": doctor["specialty"] if doctor else ""
        },
        "hospital": {
            "name": hospital["name"] if hospital else "Noma'lum shifoxona",
            "address": hospital["address"] if hospital else ""
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
