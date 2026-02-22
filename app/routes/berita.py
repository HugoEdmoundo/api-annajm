from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
from datetime import datetime
from app.database import get_session
from app.models import Berita, User, UserRole, BeritaStatus
from app.schemas import BeritaCreate, BeritaRead, BeritaUpdate
from app.auth import get_current_active_user, require_role

router = APIRouter(prefix="/api/berita", tags=["Berita"])


@router.get("/", response_model=List[BeritaRead])
def get_all_berita(
    skip: int = 0,
    limit: int = 100,
    published_only: bool = True,
    session: Session = Depends(get_session)
):
    statement = select(Berita)
    if published_only:
        statement = statement.where(Berita.status == BeritaStatus.PUBLISHED)
    statement = statement.offset(skip).limit(limit)
    berita = session.exec(statement).all()
    return berita


@router.get("/{berita_id}", response_model=BeritaRead)
def get_berita(berita_id: str, session: Session = Depends(get_session)):
    berita = session.get(Berita, berita_id)
    if not berita:
        raise HTTPException(status_code=404, detail="Berita not found")
    return berita


@router.post("/", response_model=BeritaRead, status_code=status.HTTP_201_CREATED)
def create_berita(
    berita_data: BeritaCreate,
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    new_berita = Berita(
        **berita_data.model_dump(),
        author_id=current_user.id
    )
    if new_berita.status == BeritaStatus.PUBLISHED:
        new_berita.published_at = datetime.now()
    
    session.add(new_berita)
    session.commit()
    session.refresh(new_berita)
    return new_berita


@router.put("/{berita_id}", response_model=BeritaRead)
def update_berita(
    berita_id: str,
    berita_data: BeritaUpdate,
    current_user: User = Depends(require_role([UserRole.ADMIN, UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    berita = session.get(Berita, berita_id)
    if not berita:
        raise HTTPException(status_code=404, detail="Berita not found")
    
    update_data = berita_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(berita, key, value)
    
    if berita.status == BeritaStatus.PUBLISHED and not berita.published_at:
        berita.published_at = datetime.now()
    
    berita.updated_at = datetime.now()
    session.add(berita)
    session.commit()
    session.refresh(berita)
    return berita


@router.delete("/{berita_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_berita(
    berita_id: str,
    current_user: User = Depends(require_role([UserRole.SUPERADMIN])),
    session: Session = Depends(get_session)
):
    berita = session.get(Berita, berita_id)
    if not berita:
        raise HTTPException(status_code=404, detail="Berita not found")
    
    session.delete(berita)
    session.commit()
    return None
