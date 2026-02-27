from src.config.mongo import collection
from datetime import datetime,timezone
def insert_todo(title,oid_creator):
    result = collection("todos").insert_one({
        "title" : title,
        "creator_id" : oid_creator,
        "is_completed" : False,
        "created_at" : datetime.now(timezone.utc),
        "updated_at" : None
    })
    return result.inserted_id


def find_by_id(oid):
    return collection("todos").find_one({
        "_id" : oid
    })

def find_all(oid):
    todos = collection('todos').find({"creator_id" : oid}).to_list()
    return todos