from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import date
from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship, Session

# --- Configuración básica de la app ---
app = FastAPI(title="Agrombia API 🌾", version="1.0")

# --- Configuración de base de datos ---
DATABASE_URL = "sqlite:///./agrombia.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

# --- Modelos SQLAlchemy ---
class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    rol = Column(String, default="Agricultor")
    ubicacion = Column(String, nullable=True)
    tipo_cultivo_principal = Column(String, nullable=True)
    medio_contacto = Column(String, nullable=True)

    cultivos = relationship("Cultivo", back_populates="usuario")

class Cultivo(Base):
    __tablename__ = "cultivos"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    tipo = Column(String, nullable=False)
    fecha_registro = Column(Date, nullable=False)
    id_usuario = Column(Integer, ForeignKey("usuarios.id"))

    usuario = relationship("Usuario", back_populates="cultivos")

# Crear tablas
Base.metadata.create_all(bind=engine)

# --- Esquemas Pydantic ---
class UsuarioBase(BaseModel):
    nombre: str
    email: str
    rol: str
    ubicacion: Optional[str] = None
    tipo_cultivo_principal: Optional[str] = None
    medio_contacto: Optional[str] = None

class UsuarioResponse(UsuarioBase):
    id: int
    model_config = {
        "from_attributes": True
    }

class CultivoBase(BaseModel):
    nombre: str
    tipo: str
    fecha_registro: date
    id_usuario: int

class CultivoResponse(CultivoBase):
    id: int
    model_config = {
        "from_attributes": True
    }

# --- Dependencia de base de datos ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Rutas principales ---
@app.get("/")
def root():
    return {"mensaje": "🌾 Bienvenido a Agrombia API — Gestión agrícola inteligente"}

# --- CRUD Usuarios ---
@app.post("/usuarios/", response_model=UsuarioResponse)
def crear_usuario(usuario: UsuarioBase, db: Session = Depends(get_db)):
    nuevo = Usuario(**usuario.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@app.get("/usuarios/", response_model=list[UsuarioResponse])
def listar_usuarios(db: Session = Depends(get_db)):
    return db.query(Usuario).all()

@app.get("/usuarios/{usuario_id}", response_model=UsuarioResponse)
def obtener_usuario(usuario_id: int, db: Session = Depends(get_db)):
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario

# --- CRUD Cultivos ---
@app.post("/cultivos/", response_model=CultivoResponse)
def crear_cultivo(cultivo: CultivoBase, db: Session = Depends(get_db)):
    usuario = db.query(Usuario).filter(Usuario.id == cultivo.id_usuario).first()
    if not usuario:
        raise HTTPException(status_code=400, detail="El usuario no existe")
    nuevo = Cultivo(**cultivo.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@app.get("/cultivos/", response_model=list[CultivoResponse])
def listar_cultivos(db: Session = Depends(get_db)):
    return db.query(Cultivo).all()

@app.get("/cultivos/{cultivo_id}", response_model=CultivoResponse)
def obtener_cultivo(cultivo_id: int, db: Session = Depends(get_db)):
    cultivo = db.query(Cultivo).filter(Cultivo.id == cultivo_id).first()
    if not cultivo:
        raise HTTPException(status_code=404, detail="Cultivo no encontrado")
    return cultivo
