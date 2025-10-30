from sqlmodel import SQLModel, Field
from typing import Optional
from pydantic import validator

class Libro(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    titulo: str
    autor: str
    anio_publicacion: int
    disponible: bool = True

    @validator("anio_publicacion")
    def validar_anio(cls, v):
        if v < 0 or v > 2025:
            raise ValueError("Año de publicación inválido")
        return v

class Usuario(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    correo: str
    rol: str  # admin o lector