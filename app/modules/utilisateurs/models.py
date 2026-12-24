from enum import Enum

from sqlalchemy import (
    Column, Integer, String, DateTime, ForeignKey,
    Enum as SQLEnum, CheckConstraint, func,
)
from sqlalchemy.orm import relationship

from app.core.database import Base


class RoleUtilisateur(str, Enum):
    GESTIONNAIRE = "GESTIONNAIRE"
    LIVREUR = "LIVREUR"
    CLIENT = "CLIENT"


class Utilisateur(Base):
    __tablename__ = "utilisateurs"

    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(SQLEnum(RoleUtilisateur), nullable=False)
    date_creation = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    livreur_id = Column(
        Integer, ForeignKey("livreurs.id"), nullable=True, unique=True
    )
    client_id = Column(
        Integer, ForeignKey("clients.id"), nullable=True, unique=True
    )

    livreur = relationship("Livreur")
    client = relationship("Client")

    __table_args__ = (
        CheckConstraint(
            """
            (role = 'GESTIONNAIRE' AND livreur_id IS NULL AND client_id IS NULL)
            OR
            (role = 'LIVREUR' AND livreur_id IS NOT NULL AND client_id IS NULL)
            OR
            (role = 'CLIENT' AND client_id IS NOT NULL AND livreur_id IS NULL)
            """,
            name="check_role_profil",
        ),
    )
