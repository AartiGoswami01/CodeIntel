
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from database import Base
from crud import (
    save_repository,
    get_repositories,
    get_repository
)


@pytest.fixture
def db():
    engine = create_engine("sqlite:///:memory:")

    Base.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    engine.dispose()


def sample_data():
    return {
        "repository_url": "https://github.com/user/demo",
        "total_files": 10,
        "total_functions": 20,
        "total_classes": 2,
        "graph_metrics": {
            "total_nodes": 8,
            "has_cycles": False
        }
    }


def test_save_repository(db):
    repo = save_repository(db, sample_data())

    assert repo.id is not None
    assert repo.total_files == 10


def test_get_repositories(db):
    save_repository(db, sample_data())

    assert len(get_repositories(db)) == 1


def test_get_repository(db):
    repo = save_repository(db, sample_data())

    result = get_repository(db, repo.id)

    assert result.total_functions == 20


def test_missing_repository(db):
    assert get_repository(db, 999) is None


def test_graph_metrics_storage(db):
    repo = save_repository(db, sample_data())

    result = get_repository(db, repo.id)

    assert result.graph_metrics["has_cycles"] is False
