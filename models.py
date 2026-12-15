from sqlalchemy import Integer, String, JSON
from sqlalchemy.orm import Mapped, mapped_column

from database import Base

class Repository(Base):
    __tablename__ = "repositories"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )

    repository_url: Mapped[str] = mapped_column(
        String, index=True
    )

    total_files: Mapped[int] = mapped_column(Integer)

    total_functions: Mapped[int] = mapped_column(Integer)

    total_classes: Mapped[int] = mapped_column(Integer)

    graph_metrics: Mapped[dict] = mapped_column(JSON)
