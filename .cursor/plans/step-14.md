# Step 14 - Retrieve Top Similar Chunks

## Goal
Find the most relevant context for answer generation.

## Task
Search Qdrant with question vector, filtered by `document_id`, and return top-k chunks.

## Done Criteria
- Retrieval returns ranked top-k chunks.
- Results are limited to target document.
