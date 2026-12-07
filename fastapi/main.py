from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "OEB MENGLY "}


@app.post("/")
async def root(name: str, age: int):
    return {"message": f"Hello {name}, you are {age} years old."}
