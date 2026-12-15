import tempfile
import subprocess

from schemas import GitHubRequest
from repository import (
    clone_repository,
    is_valid_github_url
)
from database import Base, engine, SessionLocal
from crud import (
    save_repository,
    get_repositories,
    get_repository
)
from pathlib import Path
from fastapi import FastAPI, HTTPException
from schemas import RepositoryRequest
from scanner import scan_repository
from analyzer import analyze_repository
from dependency_graph import build_dependency_graph
from graph_analyzer import create_graph, analyze_graph


app = FastAPI(title="CodeIntel API")

Base.metadata.create_all(bind=engine)

PROJECT_ROOT = Path(__file__).resolve().parent


@app.get("/")
def home():
    return {"message": "Welcome to CodeIntel API"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/analyze")
def analyze(request: RepositoryRequest):

    if request.repository_name.lower() != "codeintel":
        raise HTTPException(
            status_code=404,
            detail="Repository not found"
        )

    data = scan_repository(str(PROJECT_ROOT))

    data = analyze_repository(data)

    dependency_data = build_dependency_graph(data)

    G = create_graph(dependency_data)

    metrics = analyze_graph(G)

    total_functions = sum(
        len(file.get("analysis", {}).get("functions", []))
        for file in data
    )

    total_classes = sum(
        len(file.get("analysis", {}).get("classes", []))
        for file in data
    )

    return {
        "repository": request.repository_name,
        "total_files": len(data),
        "total_functions": total_functions,
        "total_classes": total_classes,
        "graph_metrics": metrics
    }


@app.post("/analyze/github")
def analyze_github(request: GitHubRequest):

    url = request.repository_url.strip()

    if not is_valid_github_url(url):
        raise HTTPException(
            status_code=400,
            detail="Invalid GitHub repository URL"
        )

    try:
        with tempfile.TemporaryDirectory() as folder:

            destination = Path(folder) / "repo"

            clone_repository(url, destination)

            data = scan_repository(str(destination))
            data = analyze_repository(data)

            dependency_data = build_dependency_graph(data)

            G = create_graph(dependency_data)
            metrics = analyze_graph(G)

            total_functions = sum(
                len(file.get("analysis", {}).get("functions", []))
                for file in data
            )

            total_classes = sum(
                len(file.get("analysis", {}).get("classes", []))
                for file in data
            )

            result = {
                "repository_url": url,
                "total_files": len(data),
                "total_functions": total_functions,
                "total_classes": total_classes,
                "graph_metrics": metrics
            }

            with SessionLocal() as db:
                repository = save_repository(db, result)
                result["id"] = repository.id

            return result

    except subprocess.TimeoutExpired:
        raise HTTPException(
            status_code=504,
            detail="Repository cloning timed out"
        )

    except subprocess.CalledProcessError:
        raise HTTPException(
            status_code=400,
            detail="Unable to clone repository"
        )

    except OSError:
        raise HTTPException(
            status_code=500,
            detail="Repository processing failed"
        )

    
@app.get("/repositories")
def list_repositories():

    with SessionLocal() as db:
        repositories = get_repositories(db)

        return [
            {
                "id": repo.id,
                "repository_url": repo.repository_url,
                "total_files": repo.total_files,
                "total_functions": repo.total_functions,
                "total_classes": repo.total_classes
            }
            for repo in repositories
        ]


@app.get("/repositories/{repository_id}")
def repository_details(repository_id: int):

    with SessionLocal() as db:
        repo = get_repository(db, repository_id)

        if repo is None:
            raise HTTPException(
                status_code=404,
                detail="Repository not found"
            )

        return {
            "id": repo.id,
            "repository_url": repo.repository_url,
            "total_files": repo.total_files,
            "total_functions": repo.total_functions,
            "total_classes": repo.total_classes,
            "graph_metrics": repo.graph_metrics
        }

    
