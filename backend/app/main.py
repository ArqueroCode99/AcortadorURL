from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from pydantic import BaseModel

from sqlalchemy.orm import Session

from .database import SessionLocal, engine
from .models import Base, URL
from .utils import generate_short_code

Base.metadata.create_all(bind=engine)

app = FastAPI()


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Modelo request
class URLRequest(BaseModel):
    url: str


# Conexion DB
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# Endpoint crear URL corta
@app.post("/shorten")
def shorten_url(
    data: URLRequest,
    db: Session = Depends(get_db)
):

    short_code = generate_short_code()

    while db.query(URL).filter(
        URL.short_code == short_code
    ).first():

        short_code = generate_short_code()

    new_url = URL(
        original_url=data.url,
        short_code=short_code
    )

    db.add(new_url)

    db.commit()

    short_url = f"http://localhost:8000/{short_code}"

    return {
        "short_url": short_url
    }


# Redireccionamiento
@app.get("/{short_code}")
def redirect_url(
    short_code: str,
    db: Session = Depends(get_db)
):

    url = db.query(URL).filter(
        URL.short_code == short_code
    ).first()

    if url:

        return RedirectResponse(url.original_url)

    return {
        "error": "URL no encontrada"
    }