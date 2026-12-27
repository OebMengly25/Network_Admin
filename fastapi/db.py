from bson import ObjectId
from pymongo import MongoClient
import os
import hashlib

PROTOCOL = "mongodb"
UESRNAME = os.getenv("MONGO_INITDB_ROOT_USERNAME")
PASSWORD = os.getenv("MONGO_INITDB_ROOT_PASSWORD")
HOST = os.getenv("MONGO_HOST")
PORT = os.getenv("MONGO_PORT")

client = MongoClient(f"{PROTOCOL}://{UESRNAME}:{PASSWORD}@{HOST}:{PORT}")
db = client["mydatabase"]


def create_collection(name: str):
    collections = db.list_collection_names()
    if name not in collections:
        db.create_collection(name)


def create_user(username: str, password: str):
    try:
        db["user"].insert_one(
            {
                "username": username,
                "password": password,
            }
        )
        print("created")
    except Exception as e:
        print(e)


def read_user():
    result = []
    for doc in db["user"].find():
        result.append(doc)
    print("read")
    return result


def update_user(id, username, password):
    db["user"].update_one(
        {
            "_id": ObjectId(id),
        },
        {
            "$set": {
                "username": username,
                "password": password,
            }
        },
    )
    print("updated")


def delete_user(id):

    db["user"].delete_one(
        {
            "_id": ObjectId(id),
        }
    )
    print("deleted")


def sign_up(username, password):
    result = None

    try:
        result = db["user"].insert_one(
            {
                "username": username,
                "password": hashlib.sha256(password.encode()).hexdigest(),
            }
        )
        print("signed up")

    except Exception as e:
        print(e)

    if result is not None:
        return True
    else:
        return False


def sign_in(username, password):
    result = None
    try:
        result = db["user"].find_one(
            {
                "username": username,
                "password": hashlib.sha256(password.encode()).hexdigest(),
            }
        )
    except Exception as e:
        print(e)

    if result is not None:
        return True
    else:
        return False


if __name__ == "__main__":
    sign_up("admin", "testing")

    # sign_in("admin", "admi")
