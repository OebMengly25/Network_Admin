from fastapi import FastAPI, Response, status
from db import *

# from starlette.status import * // from =status.HTTP_202_ACCEPTED to =HTTP_202_ACCEPTED

app = FastAPI()


@app.post("/create_user")
async def _(username, password):
    create_user(username, password)
    return "created"


@app.post("/read_user")
async def _():
    data = read_user()
    result = []
    for doc in data:
        result.append(
            {
                "_id": str(doc["_id"]),
                "username": doc["username"],
                "password": doc["password"],
            }
        )
    return result


@app.post("/update_user")
async def _(id, username, password):
    update_user(id, username, password)
    return "updated"


@app.post("/delete_user")
async def _(id):
    delete_user(id)
    return "deleted"


@app.post("/sign_up")
async def _(username, password):
    if sign_up(username, password):
        return Response(status_code=201)
    else:
        return Response(status_code=409)


@app.post("/sign_in")
async def _(username, password):
    if sign_in(username, password):
        return Response(status_code=status.HTTP_202_ACCEPTED)
    else:
        return Response(status_code=status.HTTP_401_UNAUTHORIZED)
