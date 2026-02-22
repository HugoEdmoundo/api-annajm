from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
from app.database import get_session
from app.models import Guru, User, UserRole
from app.schemas import GuruCreate, GuruRead, GuruUpdate
from app.auth import require_role

router = APIRouter(prefix="/api/guru", tags=["Guru"])


@router.get("/", response_model=List[GuruRead])
def get_all_guru(
    skip: int = 0,
    limit: int = 100,
    session: Session = Depends(get_session)
):
    statement = select(Guru).offset(skip).limit(limit)
    guru = session.exec(statement).all()
    return guru


@router.get("/{guru_id}", response_model=GuruRead)
def get_guru(guru_id: str, session: Session = Depends(get_session)):
    guru = session.get(Guru, guru_id)
    if not guru:
        raise HTTPException(status_code=404, detail="Guru not found")
    return guru


@router.post("/", response_model=GuruRead, status_code=status.HTTP_201_CREATED)
def create_guru(
    guru_data: GuruCreate,
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    new_guru = Guru(**guru_data.model_dump())
    session.add(new_guru)
    session.commit()
    session.refresh(new_guru)
    return new_guru


@router.put("/{guru_id}", response_model=GuruRead)
def update_guru(
    guru_id: str,
    guru_data: GuruUpdate,
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    guru = session.get(Guru, guru_id)
    if not guru:
        raise HTTPException(status_code=404, detail="Guru not found")
    
    update_data = guru_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(guru, key, value)
    
    session.add(guru)
    session.commit()
    session.refresh(guru)
    return guru


@router.delete("/{guru_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_guru(
    guru_id: str,
    current_user: User = Depends(require_role([UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    guru = session.get(Guru, guru_id)
    if not guru:
        raise HTTPException(status_code=404, detail="Guru not found")
    
    session.delete(guru)
    session.commit()
    return None
