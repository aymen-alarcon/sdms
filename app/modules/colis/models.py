from sqlalchemy import Column, Integer, String, ForeignKey, Enum, DateTime, func
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.modules.colis.enum import StatutColis


class Colis(Base):
    __tablename__ = "colis"

    id = Column(Integer, primary_key=True)
    reference = Column(String(50), unique=True)
    statut = Column(Enum(StatutColis, native_enum=False, create_constraint=True, name="ck_colis_statut"), default=StatutColis.CREE)
    date_creation = Column(DateTime, server_default=func.now())

    client_id = Column(Integer, ForeignKey("clients.id"))
    destinataire_id = Column(Integer, ForeignKey("destinataires.id"))
    zone_id = Column(Integer, ForeignKey("zones.id"))
    livreur_id = Column(Integer, ForeignKey("livreurs.id"), nullable=True)

    client = relationship("Client", back_populates="colis")
    destinataire = relationship("Destinataire", back_populates="colis")
    zone = relationship("Zone", back_populates="colis")
    livreur = relationship("Livreur", back_populates="colis")
    historiques = relationship("HistoriqueStatut", back_populates="colis")