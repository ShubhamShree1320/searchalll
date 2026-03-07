import logging
import asyncio
from pydantic import BaseModel
from src.retrieval.loader import DocumentLoader

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)




def main():
    print("Hello from searchalll!")
    loader = DocumentLoader()
    documents = loader.load_documents("documents")
    print(documents)


if __name__ == "__main__":
    main()
