from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlmodel import Session, select
from typing import List
from app.database import get_session
from app.models import Gelombang, Pendaftaran, User, UserRole, GelombangStatus, PendaftaranStatus
from app.schemas import GelombangCreate, GelombangRead, PendaftaranCreate, PendaftaranRead
from app.auth import require_role
from app.rate_limit import limiter

router = APIRouter(prefix="/api/ppdb", tags=["PPDB"])


# Gelombang Endpoints
@router.get("/gelombang/aktif", response_model=List[GelombangRead])
def get_gelombang_aktif(session: Session = Depends(get_session)):
    statement = select(Gelombang).where(Gelombang.status == GelombangStatus.AKTIF)
    gelombang = session.exec(statement).all()
    return gelombang


@router.get("/gelombang", response_model=List[GelombangRead])
def get_all_gelombang(
    skip: int = 0,
    limit: int = 100,
    session: Session = Depends(get_session)
):
    statement = select(Gelombang).offset(skip).limit(limit)
    gelombang = session.exec(statement).all()
    return gelombang


@router.post("/gelombang", response_model=GelombangRead, status_code=status.HTTP_201_CREATED)
def create_gelombang(
    gelombang_data: GelombangCreate,
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    new_gelombang = Gelombang(**gelombang_data.model_dump())
    session.add(new_gelombang)
    session.commit()
    session.refresh(new_gelombang)
    return new_gelombang


# Pendaftaran Endpoints (Public)
@router.post("/daftar", response_model=PendaftaranRead, status_code=status.HTTP_201_CREATED)
@limiter.limit("10/minute")
def submit_pendaftaran(
    request: Request,
    pendaftaran_data: PendaftaranCreate,
    session: Session = Depends(get_session)
):
    # Validate gelombang exists and is active
    gelombang = session.get(Gelombang, pendaftaran_data.gelombang_id)
    if not gelombang:
        raise HTTPException(status_code=404, detail="Gelombang not found")
    if gelombang.status != GelombangStatus.AKTIF:
        raise HTTPException(status_code=400, detail="Gelombang is not active")
    
    new_pendaftaran = Pendaftaran(**pendaftaran_data.model_dump())
    session.add(new_pendaftaran)
    session.commit()
    session.refresh(new_pendaftaran)
    return new_pendaftaran


# Admin Only - View All Pendaftaran
@router.get("/pendaftaran", response_model=List[PendaftaranRead])
def get_all_pendaftaran(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    statement = select(Pendaftaran).offset(skip).limit(limit)
    pendaftaran = session.exec(statement).all()
    return pendaftaran


@router.get("/pendaftaran/{pendaftaran_id}", response_model=PendaftaranRead)
def get_pendaftaran(
    pendaftaran_id: str,
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    pendaftaran = session.get(Pendaftaran, pendaftaran_id)
    if not pendaftaran:
        raise HTTPException(status_code=404, detail="Pendaftaran not found")
    return pendaftaran


@router.patch("/pendaftaran/{pendaftaran_id}/status")
def update_pendaftaran_status(
    pendaftaran_id: str,
    new_status: PendaftaranStatus,
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    pendaftaran = session.get(Pendaftaran, pendaftaran_id)
    if not pendaftaran:
        raise HTTPException(status_code=404, detail="Pendaftaran not found")
    
    pendaftaran.status = new_status
    session.add(pendaftaran)
    session.commit()
    session.refresh(pendaftaran)
    return {"message": "Status updated successfully", "new_status": new_status}
