from database import *
from sqlalchemy.orm import Session
from fastapi import Depends, FastAPI, status, Body, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
Base.metadata.create_all(bind=engine)
db = SessionLocal
app = FastAPI()
app.mount("/static", StaticFiles(directory="public"), name="static")
def get_db():
    db = SessionLocal() 
    try: yield db 
    finally: db.close()

@app.get("/")
def main():
    return FileResponse('index.html')
@app.get("/api/users")
def get_people(db: Session = Depends(get_db)):
    return db.query(Person).all()

@app.get("/api/users/{id}")
def get_person(id: int, db: Session = Depends(get_db)):
    person = db.query(Person).filter(Person.id == id).first()
    if person is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Пользователь не найден"
        )
    return person #1

@app.delete("/api/users/{id}")
def delete_person(id: int, db: Session = Depends(get_db)):
    user = db.query(Person).filter(Person.id == id).first()
    db.delete(user)
    db.commit()
    return {"status": "deleted", "id": id}

@app.post("/api/users")
def create_person(data=Body(), db: Session = Depends(get_db)): 
    person = Person(name=data["name"], age=data["age"])
    if data["age"] >= 18:
        db.add(person)
        db.commit()
        db.refresh(person)
        return person 
    else:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Доступно пользователям старше 18 лет"
        )
        
@app.put("/api/users")
def edit_user(id: int = Body(), name: str = Body(), age: int = Body(), db: Session = Depends(get_db)):
    person = db.query(Person).filter(Person.id == id).first()
    if person is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Пользователь не найден"
        )
    if age < 18:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Доступно пользователям старше 18 лет"
        )
    person.name = name
    person.age = age
    db.commit()
    db.refresh(person)
    return person #2

# @app.put("/api/users")
# def edit_user(id:int = Body(), name: str = Body(), age: int = Body(), db: Session = Depends(get_db)):
#     person = db.query(Person).filter(Person.id == id).first()
# @app.post("/api/users")
# def create_person(data = Body(), db: Session = Depends (get_db)): 
#     person = Person(name=data ["name"], age=data
#     ["age"])
#     if data["age"] > 18 :
#         db.add(person)
#         db.commit()
#         db.refresh(person)
#         return person 
#     else :
#       raise HTTPException(
#             status_code=status.HTTP_403_FORBIDDEN,
#             detail="Доступно пользователям старше 18 лет"
#         )  