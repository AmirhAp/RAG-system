from fastapi import APIRouter, Depends, HTTPException
from minio.error import S3Error

from app.modules.ingest.dependency import get_ingest_service
from app.modules.ingest.schema import (
    NotifyUploadCompleteRequest,
    NotifyUploadCompleteResponse,
    RequestUploadUrlRequest,
    RequestUploadUrlResponse,
)
from app.modules.ingest.service import IngestService


router = APIRouter(prefix="/ingest", tags=["ingest"])


@router.post("/request-upload", response_model=RequestUploadUrlResponse)
def request_upload_url(
    payload: RequestUploadUrlRequest,
    service: IngestService = Depends(get_ingest_service),
) -> RequestUploadUrlResponse:
    try:
        return service.request_upload_url(
            file_name=payload.file_name,
            folder=payload.folder,
        )
    except S3Error as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/notify-upload", response_model=NotifyUploadCompleteResponse)
def notify_upload_complete(
    payload: NotifyUploadCompleteRequest,
    service: IngestService = Depends(get_ingest_service),
) -> NotifyUploadCompleteResponse:
    try:
        response = service.notify_upload_complete(payload.object_key)
    except S3Error as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    if response is None:
        raise HTTPException(status_code=404, detail="Uploaded object was not found in MinIO.")

    return response
