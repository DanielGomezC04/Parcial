from sqlmodel import Session, select
from models import Libro

def crear_libro(session: Session, libro: Libro):
    session.add(libro)
    session.commit()
    session.refresh(libro)
    return libro

def obtener_libros(session: Session):
    return session.exec(select(Libro)).all()

def obtener_libro(session: Session, id: int):
    return session.get(Libro, id)

def eliminar_libro(session: Session, id: int):
    libro = session.get(Libro, id)
    if libro:
        session.delete(libro)
        session.commit()
        return True
    return False