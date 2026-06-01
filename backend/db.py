import os
import json
import uuid
import shutil
from datetime import datetime
from typing import List, Dict, Optional

# Vercel environment detection
IS_VERCEL = os.environ.get("VERCEL") is not None

ORIGINAL_DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

if IS_VERCEL:
    DATA_DIR = "/tmp/data"
    os.makedirs(DATA_DIR, exist_ok=True)
    
    # Initialize /tmp database files from read-only bundled assets if missing
    for filename in ["hospitals.json", "doctors.json", "certificates.json", "admins.json"]:
        dest_path = os.path.join(DATA_DIR, filename)
        if not os.path.exists(dest_path):
            src_path = os.path.join(ORIGINAL_DATA_DIR, filename)
            if os.path.exists(src_path):
                try:
                    shutil.copy2(src_path, dest_path)
                    print(f"Copied {filename} to {dest_path}")
                except Exception as e:
                    print(f"Error copying {filename} to {dest_path}: {e}")
else:
    DATA_DIR = ORIGINAL_DATA_DIR

HOSPITALS_FILE = os.path.join(DATA_DIR, "hospitals.json")
DOCTORS_FILE = os.path.join(DATA_DIR, "doctors.json")
CERTIFICATES_FILE = os.path.join(DATA_DIR, "certificates.json")
ADMINS_FILE = os.path.join(DATA_DIR, "admins.json")

def _read_json(filepath: str) -> list:
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"Error reading JSON file {filepath}: {e}")
        return []

def _write_json(filepath: str, data: list):
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Error writing JSON file {filepath}: {e}")

# Admin operations
def get_admins() -> List[Dict]:
    return _read_json(ADMINS_FILE)

def get_admin_by_username(username: str) -> Optional[Dict]:
    admins = get_admins()
    for a in admins:
        if a["username"].lower() == username.lower():
            return a
    return None

# Hospital operations
def get_hospitals() -> List[Dict]:
    return _read_json(HOSPITALS_FILE)

def get_hospital(hospital_id: str) -> Optional[Dict]:
    hospitals = get_hospitals()
    for h in hospitals:
        if h["id"] == hospital_id:
            return h
    return None

def create_hospital(name: str, address: str) -> Dict:
    hospitals = get_hospitals()
    new_hosp = {
        "id": "hosp-" + str(uuid.uuid4())[:8],
        "name": name,
        "address": address
    }
    hospitals.append(new_hosp)
    _write_json(HOSPITALS_FILE, hospitals)
    return new_hosp

def delete_hospital(hospital_id: str) -> bool:
    hospitals = get_hospitals()
    initial_len = len(hospitals)
    hospitals = [h for h in hospitals if h["id"] != hospital_id]
    
    if len(hospitals) == initial_len:
        return False
        
    _write_json(HOSPITALS_FILE, hospitals)
    
    # Cascade delete: delete doctors in this hospital
    doctors = get_doctors()
    doctors = [d for d in doctors if d["hospital_id"] != hospital_id]
    _write_json(DOCTORS_FILE, doctors)
    
    return True

# Doctor operations
def get_doctors() -> List[Dict]:
    return _read_json(DOCTORS_FILE)

def get_doctor(doctor_id: str) -> Optional[Dict]:
    doctors = get_doctors()
    for d in doctors:
        if d["id"] == doctor_id:
            return d
    return None

def get_doctor_by_username(username: str) -> Optional[Dict]:
    doctors = get_doctors()
    for d in doctors:
        if d["username"].lower() == username.lower():
            return d
    return None

def create_doctor(hospital_id: str, name: str, specialty: str, username: str, password: str) -> Dict:
    doctors = get_doctors()
    new_doc = {
        "id": "doc-" + str(uuid.uuid4())[:8],
        "hospital_id": hospital_id,
        "name": name,
        "specialty": specialty,
        "username": username,
        "password": password
    }
    doctors.append(new_doc)
    _write_json(DOCTORS_FILE, doctors)
    return new_doc

def delete_doctor(doctor_id: str) -> bool:
    doctors = get_doctors()
    initial_len = len(doctors)
    doctors = [d for d in doctors if d["id"] != doctor_id]
    
    if len(doctors) == initial_len:
        return False
        
    _write_json(DOCTORS_FILE, doctors)
    return True

# Certificate operations
def get_certificates() -> List[Dict]:
    return _read_json(CERTIFICATES_FILE)

def get_certificate(certificate_id: str) -> Optional[Dict]:
    certificates = get_certificates()
    for c in certificates:
        if c["id"] == certificate_id:
            return c
    return None

def create_certificate(
    doctor_id: str,
    hospital_id: str,
    patient_name: str,
    diagnosis: str,
    start_date: str,
    end_date: str,
    notes: str = ""
) -> Dict:
    certificates = get_certificates()
    
    new_cert = {
        "id": str(uuid.uuid4()),
        "doctor_id": doctor_id,
        "hospital_id": hospital_id,
        "patient_name": patient_name,
        "diagnosis": diagnosis,
        "start_date": start_date,
        "end_date": end_date,
        "notes": notes,
        "created_at": datetime.utcnow().isoformat(),
        "status": "active"
    }
    
    certificates.append(new_cert)
    _write_json(CERTIFICATES_FILE, certificates)
    return new_cert
