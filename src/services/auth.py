from src.config.mongo import collection
from datetime import datetime,timezone
from argon2 import PasswordHasher
def insert_new_acc(name : str ,email : str,password : str)  :
    ph = PasswordHasher()
    password_hasher = ph.hash(password)
    result = collection("users").insert_one({
        "name" : name,
        "avatar" : None,
        "email" : email,
        "password" : password_hasher,
        "created_at" : datetime.now(timezone.utc),
        "updated_at" : None
    })
    return result.inserted_id

def find_by_id(oid):
    user = collection("users").find_one({
        "_id" : oid
    })
    return user

def find_by_email(email:str):
    user = collection("users").find_one({
        "email" : email
    })
    return user

