# Step 08 - Queue Chunks in RabbitMQ

## Goal
Decouple ingestion from embedding workload.

## Task
Publish each chunk as a RabbitMQ message with `document_id` and `chunk_id`.

## Done Criteria
- One queue message per chunk.
- Required metadata included in each message.
