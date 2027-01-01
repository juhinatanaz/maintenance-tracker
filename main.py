from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()

requests = []

class Problem(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1)
    flat: str = Field(min_length=1)
    problem: str = Field(min_length=1)

@app.post("/requests")
def add_request(item: Problem):
    requests.append(item)
    return {"message": "Saved"}

@app.get("/requests")
def show_requests():
    return requests