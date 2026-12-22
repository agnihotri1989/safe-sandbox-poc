from pydantic import BaseModel, Field


class CodeExecutionResult(BaseModel):
    """Cloud Sandbox se aane wale har code run ka strict contract."""

    success: bool
    stdout: str = Field(default="", description="Python print() se aaya output")
    stderr: str = Field(default="", description="Warnings ya standard error output")
    error: str | None = Field(default=None, description="Runtime/Syntax error agar code crash hua")
    duration_ms: float = Field(ge=0.0, description="Sandbox mein code chalne ka time")