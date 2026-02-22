from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime, date
from app.models import UserRole, BeritaStatus, GelombangStatus, JenisKelamin, PendaftaranStatus, TipeOrangTua


# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    user_id: Optional[str] = None
    role: Optional[str] = None


# User Schemas
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: UserRole = UserRole.ADMIN


class UserRead(BaseModel):
    id: str
    username: str
    email: str
    role: UserRole
    is_active: bool
    created_at: datetime
    updated_at: datetime


class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None


# Category Schemas
class CategoryCreate(BaseModel):
    name: str
    type: str


class CategoryRead(BaseModel):
    id: str
    name: str
    type: str
    created_at: datetime


# Berita Schemas
class BeritaCreate(BaseModel):
    title: str
    slug: str
    content: str
    thumbnail_url: Optional[str] = None
    category_id: str
    status: BeritaStatus = BeritaStatus.DRAFT


class BeritaRead(BaseModel):
    id: str
    title: str
    slug: str
    content: str
    thumbnail_url: Optional[str]
    status: BeritaStatus
    category_id: str
    author_id: str
    published_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime


class BeritaUpdate(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = None
    content: Optional[str] = None
    thumbnail_url: Optional[str] = None
    status: Optional[BeritaStatus] = None
    category_id: Optional[str] = None


# Galeri Schemas
class GaleriCreate(BaseModel):
    title: str
    image_url: str
    category_id: str


class GaleriRead(BaseModel):
    id: str
    title: str
    image_url: str
    category_id: str
    uploaded_by: str
    created_at: datetime


class GaleriUpdate(BaseModel):
    title: Optional[str] = None
    image_url: Optional[str] = None
    category_id: Optional[str] = None


# Guru Schemas
class GuruCreate(BaseModel):
    nama: str
    nip: Optional[str] = None
    jabatan: str
    foto_url: Optional[str] = None


class GuruRead(BaseModel):
    id: str
    nama: str
    nip: Optional[str]
    jabatan: str
    foto_url: Optional[str]
    created_at: datetime


class GuruUpdate(BaseModel):
    nama: Optional[str] = None
    nip: Optional[str] = None
    jabatan: Optional[str] = None
    foto_url: Optional[str] = None


# Gelombang Schemas
class GelombangCreate(BaseModel):
    nama: str
    tahun_ajaran: str
    tanggal_mulai: date
    tanggal_selesai: date
    status: GelombangStatus = GelombangStatus.AKTIF


class GelombangRead(BaseModel):
    id: str
    nama: str
    tahun_ajaran: str
    tanggal_mulai: date
    tanggal_selesai: date
    status: GelombangStatus
    created_at: datetime


# PPDB Schemas
class OrangTuaCreate(BaseModel):
    tipe: TipeOrangTua
    nama: str
    pekerjaan: str
    no_hp: str


class DokumenCreate(BaseModel):
    jenis: str
    file_url: str


class PendaftaranCreate(BaseModel):
    gelombang_id: str
    nama_lengkap: str
    nisn: str
    jenis_kelamin: JenisKelamin
    tempat_lahir: str
    tanggal_lahir: date
    alamat: str
    asal_sekolah: str


class PendaftaranRead(BaseModel):
    id: str
    gelombang_id: str
    nama_lengkap: str
    nisn: str
    jenis_kelamin: JenisKelamin
    tempat_lahir: str
    tanggal_lahir: date
    alamat: str
    asal_sekolah: str
    status: PendaftaranStatus
    created_at: datetime
