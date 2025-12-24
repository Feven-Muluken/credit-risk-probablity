from fastapi import FastAPI
import mlflow.sklearn

app = FastAPI()
model = mlflow.sklearn.load_model("models:/BestModel/Production")

@app.post("/predict")
def predict(data: dict):
    prob = model.predict_proba([list(data.values())])[0][1]
    return {"risk_probability": prob}
