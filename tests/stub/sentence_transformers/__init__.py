# Test stand-in for sentence-transformers: hashed bag-of-words vectors with the same encode() interface,
# so the smoke test runs without downloading a model. Only used by tests/smoke_test.py.
import re, zlib
import numpy as np


class SentenceTransformer:
    def __init__(self, *args, **kwargs):
        self.max_seq_length = 256

    def encode(self, texts, batch_size=64, normalize_embeddings=True):
        X = np.zeros((len(texts), 384), dtype=np.float32)
        for n, t in enumerate(texts):
            for w in re.findall(r'[a-z0-9]+', t.lower()):
                X[n, zlib.crc32(w.encode()) % 384] += 1
        if normalize_embeddings:
            X /= np.linalg.norm(X, axis=1, keepdims=True) + 1e-9
        return X
