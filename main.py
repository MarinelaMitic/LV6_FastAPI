from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import uvicorn

# Inicijalizacija FastAPI aplikacije 
app = FastAPI(title="Studentski registar")

# Lokalna "baza podataka" u memoriji
studenti = []

# MODELI
class Student(BaseModel):
    id: int
    ime: str
    prezime: str
    godina: int
    indeks: str
    email: Optional[str] = None

class StudentUpdate(BaseModel):
    ime: Optional[str] = None
    prezime: Optional[str] = None
    godina: Optional[int] = None
    indeks: Optional[str] = None
    email: Optional[str] = None

# GET ENDPOINTI
@app.get ( "/studenti" )
def get_all_studenti(godina: Optional[int] = None):
    if godina is None:
        return studenti
    return [s for s in studenti if s["godina"] == godina]

@app.get("/studenti/{id}")
def get_student(id: int):
   for student in studenti:
       if student["id"] == id:
           return student
   raise HTTPException(
           status_code=404, 
           detail="Student nije pronadjen"
           )

# POST ENDPOINT
@app.post("/studenti", status_code=201)
def create_student(student: Student):
    for s in studenti:
        if s["id"] == student.id:
            raise HTTPException(
                status_code=400, 
                detail="Student sa tim ID-om već postoji"
            )
    studenti.append(student.dict())
    return student

# PUT ENDPOINT - potpuna zamjena resursa
@app.put("/studenti/{id}")
def update_student(id: int, student: Student):
    for i, s in enumerate(studenti):
        if s["id"] == id:
            studenti[i] = student.dict()
            return student
    raise HTTPException(
        status_code=404, 
        detail="Student nije pronađen"
    )

# PATCH ENDPOINT - djelomična izmjena resursa
@app.patch("/studenti/{id}")
def partial_update_student(id: int, student: StudentUpdate):
    for i, s in enumerate(studenti):
        if s["id"] == id:
            # Uzimamo samo ona polja koja je korisnik STVARNO poslao (exclude_unset=True)
            update_data = student.dict(exclude_unset=True)
            # Ažuriramo postojeći rječnik studenta
            studenti[i].update(update_data)
            return studenti[i]
    raise HTTPException(
        status_code=404, 
        detail="Student nije pronadjen"
        )

# DELETE ENDPOINT
@app.delete("/studenti/{id}", status_code=204)
def delete_student(id: int):
    for i, s in enumerate(studenti):
        if s["id"] == id:
            studenti.pop(i)
            return None # 204 status ne vraća nikakav tekst/body
    raise HTTPException(
        status_code=404, 
        detail="Student nije pronadjen"
        )


if __name__ == "__main__":
    # Pokretanje servera na portu 8000 sa automatskim osvježavanjem 
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)