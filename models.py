from sqlalchemy import Column, Integer, String, Boolean, Date
import db
class Tarea(db.Base):
    __tablename__="tarea"
    __table_arg__={"sqlite_autocrement": True}
    id = Column(Integer,primary_key= True) # Automaticamente esta en PK se convierte en autoincremental
    contenido = Column(String(200), nullable=False)
    hecha = Column(Boolean)
    fecha_limite = Column(Date, nullable=True)
    categoria = Column(String(100), nullable=True)

    def __init__(self, contenido, hecha, fecha_limite=None, categoria=None):
        self.contenido = contenido
        self.hecha = hecha
        self.fecha_limite = fecha_limite
        self.categoria = categoria

    def __repr__(self):
        return "Tarea {}: {} ({}) - Fecha Limite: {} - Categoria: {}".format(self.id, self.contenido, self.hecha, self.fecha_limite, self.categoria)

    def __str__(self):
        return "Tarea {}: {} ( {} ) - Fecha Limite: {} - Categoria: {}".format( self.id, self.contenido, self.hecha, self.fecha_limite, self.categoria)