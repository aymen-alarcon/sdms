from sqlalchemy import Column, Integer, String
from app.core.database import Base
from sqlalchemy.orm import relationship

class Client(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True)
    nom = Column(String(100))
    prenom = Column(String(100))
    email = Column(String(255), unique=True)
    telephone = Column(String(30))
    adresse = Column(String(255))

    colis = relationship("Colis", back_populates="client")