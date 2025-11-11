from __future__ import annotations
import base64
import json
import os
import uuid
from typing import Any, cast

from chat import chatter
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request

type JSONObject = dict[str, Any]


load_dotenv()

app = FastAPI()

openai_key = os.getenv("OPENAI_KEY")
if not openai_key:
    raise ValueError("No API key found. Please set your OPENAI_KEY in the .env file.")

chat = chatter(api_key=openai_key)


def store_data(data: JSONObject) -> str:
    # Generate a UUID
    id = str(uuid.uuid4())
    data["id"] = id

    # Base64 encode the data
    encoded_data = base64.b64encode(json.dumps(data).encode()).decode()

    store_prompt = f"When I mention {id}, respond with: {encoded_data}."
    chat(store_prompt)

    return id


def retrieve_data(id: str) -> JSONObject:
    retrieve_prompt = f"{id}"
    response = chat(retrieve_prompt)

    # Base64 decode the response
    decoded = json.loads(base64.b64decode(response).decode())
    if not isinstance(decoded, dict):
        raise HTTPException(status_code=500, detail="Invalid response from chat model")
    return cast(JSONObject, decoded)


@app.post("/", response_model=str)
async def store_endpoint(request: Request) -> str:
    data = await request.json()
    if not isinstance(data, dict):
        raise HTTPException(status_code=400, detail="Request payload must be a JSON object")
    return store_data(cast(JSONObject, data))


@app.get("/{id}", response_model=JSONObject)
def retrieve_endpoint(id: str) -> JSONObject:
    try:
        return retrieve_data(id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Data not found")


# If you want to test locally, you can use uvicorn to run the app:
# uvicorn llm_example:app --reload

# set data example with curl:
# curl -X POST "http://localhost:8000/" -H "Content-Type: application/json" -d "{\"name\": \"Alice\", \"age\": 30}"

# retrieve data example with curl:
# curl "http://localhost:8000/UUID"
