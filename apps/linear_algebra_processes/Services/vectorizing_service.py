from .embedding_service import EmbeddingService
import numpy as np
from nltk.tokenize import word_tokenize

class VectorizationService:
    def __init__(self):
        """
        Initializes the VectorizationService by loading the pre-trained word embeddings.

        The embeddings are loaded from the file specified in the settings.
        If no file is specified, the default path relative to the project's BASE_DIR is used.

        The embeddings are then used to compute the vector representation of a document.
        """
        self.embedding_service = EmbeddingService()

    def get_document_vector(self, text):
        """
        Computes the vector representation of a document based on pre-trained word embeddings.

        The method takes a string as input and returns a list of floats representing the vector
        representation of the document. The vector representation is computed by taking the mean of the
        word embeddings of the words in the document.

        If the pre-trained word embeddings haven't been loaded yet, the method returns a zero vector of
        length 20.

        The method also prints a warning message if any out-of-vocabulary words are encountered.

        Args:
            text (str): The input document as a string.

        Returns:
            list: A list of floats representing the vector representation of the document.
        """
        if self.embedding_service.word_embeddings is None:
            return np.zeros(20) # Return a zero vector if embeddings aren't loaded

        tokens = word_tokenize(text.lower()) # Lowercase for consistency
        vectors = []
        oov_words = []  # Out-of-vocabulary words

        for token in tokens:
            if token in self.embedding_service.word_to_idx:
                vectors.append(self.embedding_service.word_embeddings[self.embedding_service.word_to_idx[token]])
            else:
                oov_words.append(token)

        if oov_words:
            print(f"Warning: The following words were not found in the vocabulary: {', '.join(oov_words)}")

        if not vectors:
            return np.zeros(self.embedding_service.embedding_dim)

        return np.mean(vectors, axis=0).tolist() # Return as list for JSONField