import re
import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.dummy import DummyClassifier
from sklearn.pipeline import FeatureUnion, make_pipeline
from sklearn.preprocessing import FunctionTransformer
from phase1 import estimator, features, normalize, vectorizer


def canonical(text):
    variants = {"thumba":"tumba", "chenagide":"chennagide", "chennagidhe":"chennagide"}
    return re.sub(r"(?<![\w-])[A-Za-z]+(?![\w-])",
                  lambda match: variants.get(match[0].lower(), match[0]), text)


def perturb(text):
    mapping = {"tumba": "thumba", "thumba": "tumba", "chenagide": "chennagide",
               "chennagide": "chenagide"}
    return re.sub(r"\b\w+\b", lambda m: mapping.get(m[0].lower(), m[0]), text)


def diagnostic(text, cell):
    return np.array(features(cell, text))


class Embedding(BaseEstimator, TransformerMixin):
    """Frozen, local checkpoint. No model download or supervised encoder updates."""
    def __init__(self, checkpoint):
        self.checkpoint = checkpoint

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        import torch
        from transformers import AutoModel, AutoTokenizer
        if not hasattr(self, "_encoder"):
            self._tokenizer = AutoTokenizer.from_pretrained(self.checkpoint, local_files_only=True)
            self._encoder = AutoModel.from_pretrained(self.checkpoint, local_files_only=True).eval()
        chunks = []
        with torch.inference_mode():
            for start in range(0, len(X), 8):
                batch = self._tokenizer(list(X[start:start+8]), padding=True, truncation=True,
                                        max_length=128, return_tensors="pt")
                states = self._encoder(**batch).last_hidden_state
                mask = batch["attention_mask"].unsqueeze(-1)
                chunks.append(((states * mask).sum(1) / mask.sum(1)).numpy())
        return np.vstack(chunks)

    def __getstate__(self):
        return {k:v for k,v in super().__getstate__().items() if k not in ("_encoder", "_tokenizer")}


def model(cell, setting, checkpoint=None):
    if cell == "dummy":
        return DummyClassifier(strategy="prior")
    if cell in ("length_only", "sentiment_only"):
        return make_pipeline(FunctionTransformer(diagnostic, kw_args={"cell":cell}), estimator(cell, 1))
    if cell == "encoder":
        from sklearn.linear_model import LogisticRegression
        return make_pipeline(Embedding(checkpoint), LogisticRegression(C=setting, random_state=42))
    if cell == "hybrid":
        # Separate surface branches and a canonical character branch, balanced by fixed weights.
        base = estimator("combined_lr", setting)
        base.steps[0] = ("fusion", FeatureUnion([
            ("surface_word", vectorizer("word")), ("surface_char", vectorizer("char")),
            ("canonical_char", vectorizer("char", True))],
            transformer_weights={"surface_word":1., "surface_char":1., "canonical_char":0.5}))
        base.steps[0][1].transformer_list[-1][1].preprocessor = canonical
        return base
    base = estimator(cell, setting)
    for _, branch in base.steps[0][1].transformer_list:
        if branch.preprocessor is normalize:
            branch.preprocessor = canonical
    return base
