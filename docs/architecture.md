# Architecture:

## Technologies: 
- FastAPI 
- MinIO 
- RabbitMQ
- Qdrant
- OpenAi embeddings
- GPT model 



## endpoints: 
- POST /ingest:
    - get document
    - put the file in MinIO as Object Storage
    - start chunking the file 
    - put each chunk in Queue
    - convert each chunk from Queue into one vector using OpenAI embeddings
    - save vecotrs + its metadata into Qdrant

- POST /ask:
    - get the question
    - convert it into a vector uisng OpenAI embeddings
    - find top ranks similar vectors to it from Qdrant
    - make one prompt from the input question + related chunks
    - call the llm to make the answer
    - return the answer to user

