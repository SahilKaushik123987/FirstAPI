from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db = {
    1: {"name": "Sahil", "age": 32},
    2: {"name": "Dumbani", "age": 31},
    3: {"name": "CuluKula", "age": 35}

}

class User(BaseModel):
    name:str
    age:int

@app.put("/Sahil/user_update/{user_id}") #giving user id here will help api to understand what data is need to be updated

def user_update(user_id:int , user:User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {"message":"User data updated", "user":user_db[user_id]}
    else:
        return {"message": "User not found"}

@app.delete("/Sahil/delete_user")

def user_delete(user_id:int , user:User):
    if user_id in user_db:
        del user_db[user_id]
        print(user_db)
        return {"message":"User data deleted"}
    else:
        return {"message": "User not found"}