
from sqlalchemy import select

from models import Repository


def save_repository(db, data):

    repository = Repository(
        repository_url=data["repository_url"],
        total_files=data["total_files"],
        total_functions=data["total_functions"],
        total_classes=data["total_classes"],
        graph_metrics=data["graph_metrics"]
    )

    db.add(repository)
    db.commit()
    db.refresh(repository)

    return repository


def get_repositories(db):
    statement = select(Repository).order_by(
        Repository.id.desc()
    )

    return db.scalars(statement).all()


def get_repository(db, repository_id):
    return db.get(Repository, repository_id)
