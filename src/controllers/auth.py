from fastapi import APIRouter,Body,HTTPException
from src.models.auth import RegisterRequest,ProfileResponse,LoginRequest,ProfileWithTokenResponse
from src.services.auth import insert_new_acc,find_by_id,find_by_email
from argon2 import PasswordHasher
from cryptography.fernet import Fernet
from datetime import datetime,timezone,timedelta
import jwt
import os
import json

auth_router = APIRouter()

@auth_router.post("/api/auth/register",tags=["Authentication"],summary="to register account")
async def register(body : RegisterRequest = Body() ) -> ProfileResponse:
    oid = insert_new_acc(body.name,body.email,body.password)
    user = find_by_id(oid)
    return ProfileResponse(
        id=str(user["_id"]),
        avatar=user["avatar"],
        name=(user["name"]),
        email=user["email"],
    )

@auth_router.post("/api/auth/login",tags=["Authentication"],summary="to login into system")
async def login(body : LoginRequest = Body()) -> ProfileWithTokenResponse :
    # verify email
    user = find_by_email(body.email)
    if user is None: 
        # 401 unauthorized
        raise HTTPException(status_code=401,detail="Invalid email or password")
    ph = PasswordHasher()
    # verify password
    try: 
        ph.verify(user["password"],body.password)
    except Exception as e:
        raise HTTPException(status_code=401,detail="Incorrect Email And Password")
    
    data = { "email" : user["email"], 'id' : str(user['_id'])}
    # convert dict to string
    data_str = json.dumps(data)
    key = os.getenv("ENCRYPTION_KEY")

    f = Fernet(key.encode())
    data_encrypted = f.encrypt(data_str.encode()).decode()
    
    

    exp = datetime.now(timezone.utc) + timedelta(days=365)
    # generate token
    token = jwt.encode({"data" : data_encrypted, 'exp' : exp }, os.getenv("JWT_SECRET_KEY"), algorithm="HS256" )

    return ProfileWithTokenResponse(
        id=str(user["_id"]),
        avatar=user["avatar"],
        name=(user["name"]),
        email=user["email"],
        token=token,
    )