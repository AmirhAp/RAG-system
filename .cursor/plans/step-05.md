# Step 05 - Upload File to MinIO

## Goal
Store raw documents before downstream processing.

## Task
On ingest, upload file to MinIO and return a generated `document_id`.

## Done Criteria
- File exists in MinIO bucket.
- API returns valid `document_id`.
