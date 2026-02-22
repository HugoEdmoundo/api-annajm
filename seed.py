from sqlmodel import Session
from datetime import datetime, date
from app.database import engine, create_db_and_tables
from app.models import (
    User, UserRole, Category, CategoryType, Berita, BeritaStatus,
    Galeri, Guru, Gelombang, GelombangStatus
)
from app.auth import get_password_hash


def seed_database():
    print("🌱 Starting database seeding...")
    
    # Create tables
    create_db_and_tables()
    
    with Session(engine) as session:
        # Seed Users
        print("👤 Seeding users...")
        superadmin = User(
            username="superadmin",
            email="superadmin@school.com",
            hashed_password=get_password_hash("superadmin123"),
            role=UserRole.SUPERADMIN
        )
        admin = User(
            username="admin",
            email="admin@school.com",
            hashed_password=get_password_hash("admin123"),
            role=UserRole.ADMIN
        )
        editor = User(
            username="editor",
            email="editor@school.com",
            hashed_password=get_password_hash("editor123"),
            role=UserRole.EDITOR
        )
        session.add_all([superadmin, admin, editor])
        session.commit()
        session.refresh(superadmin)
        session.refresh(admin)
        
        # Seed Categories
        print("📁 Seeding categories...")
        cat_berita_umum = Category(name="Umum", type=CategoryType.BERITA)
        cat_berita_prestasi = Category(name="Prestasi", type=CategoryType.BERITA)
        cat_galeri_kegiatan = Category(name="Kegiatan", type=CategoryType.GALERI)
        cat_galeri_fasilitas = Category(name="Fasilitas", type=CategoryType.GALERI)
        session.add_all([cat_berita_umum, cat_berita_prestasi, cat_galeri_kegiatan, cat_galeri_fasilitas])
        session.commit()
        session.refresh(cat_berita_umum)
        session.refresh(cat_galeri_kegiatan)
        
        # Seed Berita
        print("📰 Seeding berita...")
        berita1 = Berita(
            title="Selamat Datang di Website Sekolah Kami",
            slug="selamat-datang-di-website-sekolah-kami",
            content="Ini adalah berita pertama di website sekolah kami. Selamat datang!",
            thumbnail_url="/images/berita1.jpg",
            status=BeritaStatus.PUBLISHED,
            category_id=cat_berita_umum.id,
            author_id=admin.id,
            published_at=datetime.now()
        )
        berita2 = Berita(
            title="Siswa Kami Raih Juara 1 Olimpiade Matematika",
            slug="siswa-kami-raih-juara-1-olimpiade-matematika",
            content="Prestasi membanggakan dari siswa kami yang berhasil meraih juara 1.",
            thumbnail_url="/images/berita2.jpg",
            status=BeritaStatus.PUBLISHED,
            category_id=cat_berita_prestasi.id,
            author_id=admin.id,
            published_at=datetime.now()
        )
        session.add_all([berita1, berita2])
        session.commit()
        
        # Seed Galeri
        print("🖼️ Seeding galeri...")
        galeri1 = Galeri(
            title="Upacara Bendera Senin",
            image_url="/images/galeri1.jpg",
            category_id=cat_galeri_kegiatan.id,
            uploaded_by=admin.id
        )
        galeri2 = Galeri(
            title="Ruang Kelas Baru",
            image_url="/images/galeri2.jpg",
            category_id=cat_galeri_fasilitas.id,
            uploaded_by=admin.id
        )
        session.add_all([galeri1, galeri2])
        session.commit()
        
        # Seed Guru
        print("👨‍🏫 Seeding guru...")
        guru1 = Guru(
            nama="Budi Santoso, S.Pd",
            nip="198501012010011001",
            jabatan="Kepala Sekolah",
            foto_url="/images/guru1.jpg"
        )
        guru2 = Guru(
            nama="Siti Aminah, S.Pd",
            nip="199002152015022001",
            jabatan="Guru Matematika",
            foto_url="/images/guru2.jpg"
        )
        session.add_all([guru1, guru2])
        session.commit()
        
        # Seed Gelombang PPDB
        print("📅 Seeding gelombang PPDB...")
        gelombang1 = Gelombang(
            nama="Gelombang 1",
            tahun_ajaran="2026/2027",
            tanggal_mulai=date(2026, 3, 1),
            tanggal_selesai=date(2026, 4, 30),
            status=GelombangStatus.AKTIF
        )
        gelombang2 = Gelombang(
            nama="Gelombang 2",
            tahun_ajaran="2026/2027",
            tanggal_mulai=date(2026, 5, 1),
            tanggal_selesai=date(2026, 6, 30),
            status=GelombangStatus.TUTUP
        )
        session.add_all([gelombang1, gelombang2])
        session.commit()
        
        print("✅ Database seeding completed successfully!")
        print("\n📋 Default Credentials:")
        print("   Superadmin - username: superadmin, password: superadmin123")
        print("   Admin      - username: admin, password: admin123")
        print("   Editor     - username: editor, password: editor123")


if __name__ == "__main__":
    seed_database()
