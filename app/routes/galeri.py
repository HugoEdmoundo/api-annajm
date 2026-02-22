from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
from app.database import get_session
from app.models import Galeri, User, UserRole
from app.schemas import GaleriCreate, GaleriRead, GaleriUpdate
from app.auth import get_current_active_user, require_role

router = APIRouter(prefix="/api/galeri", tags=["Galeri"])


@router.get("/", response_model=List[GaleriRead])
def get_all_galeri(
    skip: int = 0,
    limit: int = 100,
    session: Session = Depends(get_session)
):
    statement = select(Galeri).offset(skip).limit(limit)
    galeri = session.exec(statement).all()
    return galeri


@router.get("/{galeri_id}", response_model=GaleriRead)
def get_galeri(galeri_id: str, session: Session = Depends(get_session)):
    galeri = session.get(Galeri, galeri_id)
    if not galeri:
        raise HTTPException(status_code=404, detail="Galeri not found")
    return galeri


@router.post("/", response_model=GaleriRead, status_code=status.HTTP_201_CREATED)
def create_galeri(
    galeri_data: GaleriCreate,
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    new_galeri = Galeri(
        **galeri_data.model_dump(),
        uploaded_by=current_user.id
    )
    session.add(new_galeri)
    session.commit()
    session.refresh(new_galeri)
    return new_galeri


@router.put("/{galeri_id}", response_model=GaleriRead)
def update_galeri(
    galeri_id: str,
    galeri_data: GaleriUpdate,
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    galeri = session.get(Galeri, galeri_id)
    if not galeri:
        raise HTTPException(status_code=404, detail="Galeri not found")
    
    update_data = galeri_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(galeri, key, value)
    
    session.add(galeri)
    session.commit()
    session.refresh(galeri)
    return galeri


@router.delete("/{galeri_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_galeri(
    galeri_id: str,
    current_user: User = Depends(require_role([UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    galeri = session.get(Galeri, galeri_id)
    if not galeri:
        raise HTTPException(status_code=404, detail="Galeri not found")
    
    session.delete(galeri)
    session.commit()
    return None
