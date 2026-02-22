from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, date
from typing import Optional, List
from enum import Enum
import uuid


def generate_uuid():
    return str(uuid.uuid4())


class UserRole(str, Enum):
    SUPERADMIN = "superadmin"
    ADMIN = "admin"
    EDITOR = "editor"


class BeritaStatus(str, Enum):
    DRAFT = "draft"
    PUBLISHED = "published"


class CategoryType(str, Enum):
    BERITA = "berita"
    GALERI = "galeri"


class GelombangStatus(str, Enum):
    AKTIF = "aktif"
    TUTUP = "tutup"


class JenisKelamin(str, Enum):
    LAKI = "laki-laki"
    PEREMPUAN = "perempuan"


class PendaftaranStatus(str, Enum):
    PENDING = "pending"
    DITERIMA = "diterima"
    DITOLAK = "ditolak"


class TipeOrangTua(str, Enum):
    AYAH = "ayah"
    IBU = "ibu"
    WALI = "wali"


# User Model
class User(SQLModel, table=True):
    __tablename__ = "user"
    
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    username: str = Field(unique=True, index=True, max_length=100)
    email: str = Field(unique=True, index=True, max_length=255)
    hashed_password: str = Field(max_length=255)
    role: UserRole = Field(default=UserRole.ADMIN)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    # Relationships
    berita: List["Berita"] = Relationship(back_populates="author")
    galeri: List["Galeri"] = Relationship(back_populates="uploader")


# Category Model
class Category(SQLModel, table=True):
    __tablename__ = "category"
    
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    name: str = Field(unique=True, max_length=100)
    type: CategoryType
    created_at: datetime = Field(default_factory=datetime.now)
    
    # Relationships
    berita: List["Berita"] = Relationship(back_populates="category")
    galeri: List["Galeri"] = Relationship(back_populates="category")


# Berita Model
class Berita(SQLModel, table=True):
    __tablename__ = "berita"
    
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    title: str = Field(max_length=500)
    slug: str = Field(unique=True, index=True, max_length=500)
    content: str
    thumbnail_url: Optional[str] = Field(default=None, max_length=500)
    status: BeritaStatus = Field(default=BeritaStatus.DRAFT)
    category_id: str = Field(foreign_key="category.id")
    author_id: str = Field(foreign_key="user.id")
    published_at: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
    # Relationships
    category: Category = Relationship(back_populates="berita")
    author: User = Relationship(back_populates="berita")


# Galeri Model
class Galeri(SQLModel, table=True):
    __tablename__ = "galeri"
    
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    title: str = Field(max_length=500)
    image_url: str = Field(max_length=500)
    category_id: str = Field(foreign_key="category.id")
    uploaded_by: str = Field(foreign_key="user.id")
    created_at: datetime = Field(default_factory=datetime.now)
    
    # Relationships
    category: Category = Relationship(back_populates="galeri")
    uploader: User = Relationship(back_populates="galeri")


# Guru Model
class Guru(SQLModel, table=True):
    __tablename__ = "guru"
    
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    nama: str = Field(max_length=255)
    nip: Optional[str] = Field(default=None, unique=True, index=True, max_length=100)
    jabatan: str = Field(max_length=255)
    foto_url: Optional[str] = Field(default=None, max_length=500)
    created_at: datetime = Field(default_factory=datetime.now)


# Gelombang PPDB Model
class Gelombang(SQLModel, table=True):
    __tablename__ = "gelombang"
    
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    nama: str = Field(max_length=100)
    tahun_ajaran: str = Field(index=True, max_length=50)
    tanggal_mulai: date
    tanggal_selesai: date
    status: GelombangStatus = Field(default=GelombangStatus.AKTIF)
    created_at: datetime = Field(default_factory=datetime.now)
    
    # Relationships
    pendaftaran: List["Pendaftaran"] = Relationship(back_populates="gelombang")


# Pendaftaran PPDB Model
class Pendaftaran(SQLModel, table=True):
    __tablename__ = "pendaftaran"
    
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    gelombang_id: str = Field(foreign_key="gelombang.id")
    nama_lengkap: str = Field(max_length=255)
    nisn: str = Field(index=True, max_length=50)
    jenis_kelamin: JenisKelamin
    tempat_lahir: str = Field(max_length=255)
    tanggal_lahir: date
    alamat: str
    asal_sekolah: str = Field(max_length=255)
    status: PendaftaranStatus = Field(default=PendaftaranStatus.PENDING)
    created_at: datetime = Field(default_factory=datetime.now)
    
    # Relationships
    gelombang: Gelombang = Relationship(back_populates="pendaftaran")
    orang_tua: List["OrangTua"] = Relationship(back_populates="pendaftaran")
    dokumen: List["DokumenPPDB"] = Relationship(back_populates="pendaftaran")


# Orang Tua Model
class OrangTua(SQLModel, table=True):
    __tablename__ = "orang_tua"
    
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    pendaftaran_id: str = Field(foreign_key="pendaftaran.id")
    tipe: TipeOrangTua
    nama: str = Field(max_length=255)
    pekerjaan: str = Field(max_length=255)
    no_hp: str = Field(max_length=50)
    
    # Relationships
    pendaftaran: Pendaftaran = Relationship(back_populates="orang_tua")


# Dokumen PPDB Model
class DokumenPPDB(SQLModel, table=True):
    __tablename__ = "dokumen_ppdb"
    
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    pendaftaran_id: str = Field(foreign_key="pendaftaran.id")
    jenis: str = Field(max_length=100)
    file_url: str = Field(max_length=500)
    uploaded_at: datetime = Field(default_factory=datetime.now)
    
    # Relationships
    pendaftaran: Pendaftaran = Relationship(back_populates="dokumen")
