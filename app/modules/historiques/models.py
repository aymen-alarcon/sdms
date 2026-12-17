from sqlalchemy import (
    Column, Integer, String, ForeignKey,
    Enum, DateTime, func
)
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.modules.colis.enum import StatutColis


class HistoriqueStatut(Base):
    __tablename__ = "historiques"

    id = Column(Integer, primary_key=True)

    colis_id = Column(
        Integer, ForeignKey("colis.id"), nullable=False
    )

    ancien_statut = Column(
        Enum(
            StatutColis,
            native_enum=False,
            create_constraint=True,
            name="ck_historique_ancien_statut"
        ),
        nullable=True
    )

    nouveau_statut = Column(
        Enum(
            StatutColis,
            native_enum=False,
            create_constraint=True,
            name="ck_historique_nouveau_statut"
        ),
        nullable=False
    )

    commentaire = Column(String(255), nullable=True)

    date_changement = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    colis = relationship(
        "Colis", back_populates="historiques"
    )