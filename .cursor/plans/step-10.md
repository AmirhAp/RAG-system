# Step 10 - Generate Chunk Embeddings

## Goal
Convert each chunk into a vector representation.

## Task
In worker, call OpenAI embeddings API for every chunk message.

## Done Criteria
- Each chunk has one embedding vector.
- Failures are surfaced for retry handling.
