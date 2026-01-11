from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

def build_model(preprocessor):
    return Pipeline(steps=[
        ("preprocess", preprocessor),
        ("classifier", LogisticRegression(
            solver="lbfgs",
            max_iter=1000
        ))
    ])
