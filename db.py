from  sqlalchemy import create_engine
from sqlalchemy.ext.declarative import  declarative_base
from sqlalchemy.orm import sessionmaker, Session

# El ingine permite a SQLAlchemy comunicarse con la base de datos
# https://doccs.sqlalchemy.org/en/14/core/engines.html
engine = create_engine("sqlite:///database/tareas.db",
                       connect_args={"check_same_thread": False})
# Advertencia, crear el engine no conecta inmediantamente a la base de datos

# Ahora crearemos la sesion, lo que nos permite realizar transacciones dentro de la DB
Session = sessionmaker(bind=engine)
session = Session()

# Esta clase se encarga de mapear la info de las clases en las que hereda y
# y vincular su informacion a tablas de la base de datos
Base = declarative_base()