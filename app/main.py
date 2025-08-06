import os
import sys
from typing import Dict, List, Optional
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Depends, Query, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, JSON
from sqlalchemy.future import select
from dotenv import load_dotenv


class LoginRequest(BaseModel):
    phone: str
    password: str

class LoginResponse(BaseModel):
    success: bool
    message: str
    data: Dict[str, str]

class WheelSpecCreate(BaseModel):
    formNumber: str
    submittedBy: str
    submittedDate: str
    fields: Dict[str, str]

class WheelSpecResponse(BaseModel):
    formNumber: str
    submittedBy: str
    submittedDate: str
    fields: Dict[str, str]
    status: str
Base = declarative_base()

class WheelSpecDB(Base):
    __tablename__ = "wheel_specifications"
    id = Column(Integer, primary_key=True, index=True)
    form_number = Column(String, index=True)
    submitted_by = Column(String)
    submitted_date = Column(String)
    fields = Column(JSON)
    status = Column(String, default="pending")

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    print(">>> [FATAL ERROR] DATABASE_URL not set. Exiting.")
    sys.exit(1)

engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

async def init_db():
    async with engine.begin() as conn:
        print(">>> [DB-SETUP] Creating database tables (if they don't exist)...")
        await conn.run_sync(Base.metadata.create_all)

@asynccontextmanager
async def lifespan(app: FastAPI):
    print(">>> [STARTUP] Application is starting up...")
    await init_db()
    yield
    print(">>> [SHUTDOWN] Application is shutting down...")
    await engine.dispose()

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


# Login Endpoint
@app.post("/api/users/login/", response_model=LoginResponse)
async def login(data: LoginRequest):
    if data.phone == "9632587412" and data.password == "tush@12345":
        print("successful login ")
        return {
            "success": True,
            "message": "Login successful.",
            "data": { "user_id": "user_id_1234", "name": "test user", "token": "test_token" }
        }
    raise HTTPException(status_code=401, detail="Invalid phone or password")

# SUBMIT WHEEL FORM ENDPOINT (FINAL CORRECTED VERSION)
@app.post("/api/forms/wheel-specifications", status_code=status.HTTP_201_CREATED, response_model=WheelSpecResponse)
async def submit_wheel_spec(data: WheelSpecCreate, db: AsyncSession = Depends(get_db)):
    print("\n--- NEW DEBUG LOG ---")
    print(f">>> [BACKEND RECEIVED] POST request to wheel-specifications received.")
    print(f">>> [BACKEND RECEIVED] Request body: {data.model_dump_json(indent=2)}")
    
    try:
        print(">>> [DB ACTION] Mapping Pydantic model to SQLAlchemy model.")
        wheel = WheelSpecDB(
            form_number=data.formNumber,
            submitted_by=data.submittedBy,
            submitted_date=data.submittedDate,
            fields=data.fields
        )
        
        db.add(wheel)
        await db.commit()
        await db.refresh(wheel)
        
        print(f">>> [DB SUCCESS] Record successfully created with ID: {wheel.id}.")
        return {
            "formNumber": wheel.form_number,
            "submittedBy": wheel.submitted_by,
            "submittedDate": wheel.submitted_date,
            "fields": wheel.fields,
            "status": wheel.status
        }
    except Exception as e:
        print(f">>> [DB ERROR] An error occurred while saving the record. Error: {e}")
        await db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Submission failed. Error: {str(e)}"
        )

# Retrieve Wheel Specs Endpoint
@app.get("/api/forms/wheel-specifications", response_model=List[WheelSpecResponse])
async def get_wheel_specs(
    formNumber: Optional[str] = Query(None),
    submittedBy: Optional[str] = Query(None),
    submittedDate: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db)
):
    query = select(WheelSpecDB)
    if formNumber:
        query = query.where(WheelSpecDB.form_number == formNumber)
    if submittedBy:
        query = query.where(WheelSpecDB.submitted_by == submittedBy)
    if submittedDate:
        query = query.where(WheelSpecDB.submitted_date == submittedDate)
    
    result = await db.execute(query)
    records = result.scalars().all()
    
    return [
        {
            "formNumber": rec.form_number,
            "submittedBy": rec.submitted_by,
            "submittedDate": rec.submitted_date,
            "fields": rec.fields,
            "status": rec.status
        }
        for rec in records
    ]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app)