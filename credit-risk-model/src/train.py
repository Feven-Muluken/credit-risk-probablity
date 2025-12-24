import mlflow
import mlflow.sklearn
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

def train_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    with mlflow.start_run():
        model = LogisticRegression()
        model.fit(X_train, y_train)

        preds = model.predict_proba(X_test)[:,1]
        auc = roc_auc_score(y_test, preds)

        mlflow.log_metric("roc_auc", auc)
        mlflow.sklearn.log_model(model, "model")

    return model
