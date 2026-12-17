from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.core.database import Base


class Destinataire(Base):
    __tablename__ = "destinataires"

    id = Column(Integer, primary_key=True)
    nom = Column(String(100))
    prenom = Column(String(100))
    telephone = Column(String(30))
    adresse = Column(String(255))

    colis = relationship("Colis", back_populates="destinataire")