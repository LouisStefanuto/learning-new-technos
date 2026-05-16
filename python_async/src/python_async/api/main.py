import uvicorn
from fastapi import FastAPI

app = FastAPI()

# If interested in versioning the API:
# https://sailokesh.hashnode.dev/versioning-of-a-fastapi-application


@app.get("/")
async def root() -> dict[str, str]:
    return {"msg": "Hello world"}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
