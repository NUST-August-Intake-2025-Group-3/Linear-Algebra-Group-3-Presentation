"""
    This service coovers creating the embeddings for the cv processor to use.
    This covers creating a vectorized version of each cv
"""
import os
import numpy as np
import nltk
from config import settings

class EmbeddingService:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(EmbeddingService, cls).__new__(cls, *args, **kwargs)
        return cls._instance

    def __init__(self, file_path=None):
        if not hasattr(self, 'initialized'):  # Avoid re-initialization
            if file_path is None:
                # Default path relative to the project's BASE_DIR
                file_path = os.path.join(settings.BASE_DIR, 'svd_embeddings.npz')
            self.word_embeddings, self.word_to_idx = self.load_embeddings(file_path)
            self.embedding_dim = self.word_embeddings.shape[1]
            self.initialized = True

    def load_embeddings(self, file_path):
        try:
            data = np.load(file_path, allow_pickle=True)
            word_embeddings = data['embeddings']
            word_to_idx = data['word_to_idx'].item()
            print(f"Embeddings loaded successfully from {file_path}")
            return word_embeddings, word_to_idx
        except FileNotFoundError:
            print(f"Error: Embedding file not found at {file_path}")
            # In a real app, you might raise an exception or handle this more gracefully
            return None, None