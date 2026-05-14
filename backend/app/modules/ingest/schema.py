from pydantic import BaseModel, Field


class RequestUploadUrlRequest(BaseModel):
    file_name: str = Field(min_length=1)
    folder: str = Field(default="uploads")


class RequestUploadUrlResponse(BaseModel):
    bucket_name: str
    object_key: str
    upload_url: str
    expires_in_seconds: int


class NotifyUploadCompleteRequest(BaseModel):
    object_key: str = Field(min_length=1)


class NotifyUploadCompleteResponse(BaseModel):
    object_key: str
    uploaded: bool
    size: int
    etag: str
