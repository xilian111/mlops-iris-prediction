from pathlib import Path

import joblib
from pydantic import BaseModel

from fastapi import FastAPI
from pymongo import MongoClient

app = FastAPI()

client = MongoClient("mongo", 27017)
db = client.test_database
collection = db.test_collection


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/add/{fruit}")
async def add_fruit(fruit: str):
    result = collection.insert_one({"fruit": fruit})
    return {"id": str(result.inserted_id)}


@app.get("/list")
async def list_fruits():
    return {"results": list(collection.find({}, {"_id": False}))}

model_path = Path(__file__).with_name("model.pkl")
bundle = joblib.load(model_path)
model = bundle["model"]
target_names = bundle["target_names"]


class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float


@app.post("/predict")
def predict(item: IrisInput):
    features = [[
        item.sepal_length,
        item.sepal_width,
        item.petal_length,
        item.petal_width,
    ]]

    class_id = int(model.predict(features)[0])

    return {"prediction": target_names[class_id]}