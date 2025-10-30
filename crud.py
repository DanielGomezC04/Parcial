from sqlmodel import Session, select
from models import Libro, Usuario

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

def buscar_libros_por_titulo(session: Session, titulo: str):
    statement = select(Libro).where(Libro.titulo.contains(titulo))
    return session.exec(statement).all()


def crear_usuario(session: Session, usuario: Usuario):
    session.add(usuario)
    session.commit()
    session.refresh(usuario)
    return usuario

def obtener_usuarios(session: Session):
    return session.exec(select(Usuario)).all()

def eliminar_usuario(session: Session, id: int):
    usuario = session.get(Usuario, id)
    if usuario:
        session.delete(usuario)
        session.commit()
        return True
    return False