import logging
import asyncio
from pydantic import BaseModel
from src.retrieval.loader import DocumentLoader
from src.retrieval.embeddings import DocumentEmbedder

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    print("Hello from searchalll!")
    loader = DocumentLoader()
    documents = loader.load_documents("documents")
    embeddings = DocumentEmbedder()
    embeddings.embed_documents(documents)
    print(embeddings.embed_query("What is the capital of France?"))

if __name__ == "__main__":
    main()
