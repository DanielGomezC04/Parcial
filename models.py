from sqlmodel import SQLModel, Field
from typing import Optional

class Libro(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    titulo: str
    autor: str
    anio_publicacion: int
    disponible: bool = True

class Usuario(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    correo: str
    rol: str  # admin o lector