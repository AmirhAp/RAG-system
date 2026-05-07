from pydantic import BaseModel, ConfigDict, Field


class IngestMetadata(BaseModel):
    model_config = ConfigDict(extra="forbid")

    source: str | None = Field(default=None, description="Optional source label for the file")
    tags: list[str] = Field(default_factory=list, description="Optional tags for later filtering")


class IngestRequestContract(BaseModel):
    model_config = ConfigDict(extra="forbid")

    filename: str = Field(..., description="Uploaded file name")
    content_type: str | None = Field(default=None, description="Uploaded file content type")
    metadata: IngestMetadata | None = Field(default=None, description="Optional file metadata")


class IngestResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    document_id: str = Field(..., description="Unique id of the stored document")
