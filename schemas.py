
from pydantic import BaseModel


class RepositoryRequest(BaseModel):
    repository_name: str


class GitHubRequest(BaseModel):
    repository_url: str
