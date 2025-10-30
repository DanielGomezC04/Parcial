from fastapi import FastAPI, Depends
from sqlmodel import Session
from database import init_db, get_session
from models import Libro, Usuario
import crud

app = FastAPI(title="Sistema de Biblioteca", version="1.0")

@app.on_event("startup")
def startup():
    init_db()

# RUTAS DE LIBROS
@app.post("/libros/")
def crear_libro(libro: Libro, session: Session = Depends(get_session)):
    return crud.crear_libro(session, libro)

@app.get("/libros/")
def listar_libros(session: Session = Depends(get_session)):
    return crud.obtener_libros(session)

@app.get("/libros/{id}")
def obtener_libro(id: int, session: Session = Depends(get_session)):
    return crud.obtener_libro(session, id)

@app.delete("/libros/{id}")
def eliminar_libro(id: int, session: Session = Depends(get_session)):
    return {"eliminado": crud.eliminar_libro(session, id)}

@app.get("/libros/buscar/{titulo}")
def buscar_libros(titulo: str, session: Session = Depends(get_session)):
    return crud.buscar_libros_por_titulo(session, titulo)

# USUARIOS
@app.post("/usuarios/")
def crear_usuario(usuario: Usuario, session: Session = Depends(get_session)):
    return crud.crear_usuario(session, usuario)

@app.get("/usuarios/")
def listar_usuarios(session: Session = Depends(get_session)):
    return crud.obtener_usuarios(session)

@app.delete("/usuarios/{id}")
def eliminar_usuario(id: int, session: Session = Depends(get_session)):
    return {"eliminado": crud.eliminar_usuario(session, id)}

# incio
@app.get("/")
def root():
    return {
        "app": "Sistema de Gestión de Biblioteca",
        "version": "1.0",
        "autor": "Daniel Gómez",
        "documentación": "/docs"
    }