from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from scalar_fastapi import get_scalar_api_reference
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from app.config import get_settings
from app.database import create_db_and_tables
from app.routes import auth, berita, galeri, guru, ppdb
from app.middleware import LoggingMiddleware
from app.rate_limit import limiter

settings = get_settings()

app = FastAPI(
    title="School API",
    description="Production-ready REST API for School CMS & PPDB System",
    version="1.0.0",
    docs_url=None,  # Disable default Swagger UI
    redoc_url=None  # Disable ReDoc
)

# Rate Limiter
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Logging Middleware
app.add_middleware(LoggingMiddleware)

# CORS Middleware
origins = settings.ALLOWED_ORIGINS.split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Scalar API Documentation
@app.get("/docs", include_in_schema=False)
async def scalar_html():
    return get_scalar_api_reference(
        openapi_url="/openapi.json",
        title="School API Documentation",
    )


# Include Routers
app.include_router(auth.router)
app.include_router(berita.router)
app.include_router(galeri.router)
app.include_router(guru.router)
app.include_router(ppdb.router)


# Startup Event
@app.on_event("startup")
def on_startup():
    create_db_and_tables()


# Health Check
@app.get("/", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "message": "School API is running",
        "version": "1.0.0"
    }
