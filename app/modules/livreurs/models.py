from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base


class Livreur(Base):
    __tablename__ = "livreurs"

    id = Column(Integer, primary_key=True)
    nom = Column(String(100))
    prenom = Column(String(100))
    telephone = Column(String(30))

    zone_id = Column(Integer, ForeignKey("zones.id"))

    zone = relationship("Zone", back_populates="livreurs")
    colis = relationship("Colis", back_populates="livreur")