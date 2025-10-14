from fastapi import FastAPI, status, Response, HTTPException
from pydantic import BaseModel
from typing import Optional
import uvicorn
import httpx
import psycopg2
from psycopg2.extras import RealDictCursor
import time

app = FastAPI()

class User(BaseModel):
    name: str

while True:
    try:
        connect = psycopg2.connect(
            host='localhost',
            port=5000,
            database='fastapi',
            user='postgres',
            password='Password',
            cursor_factory=RealDictCursor,
        )
        cursor = connect.cursor()
        print("database connection successful!")
        break
    except Exception as error:
        print("database connection failed!")
        print("error: ", error)
        time.sleep(3)

@app.get('/users')
def get_all_users():
    cursor.execute(''' SELECT * FROM moodify''')
    all_users = cursor.fetchall()
    return all_users

#user logs in their mood
@app.post('users/user_id')
def log_mood(user:User):
    cursor.execute('''
    INSERT INTO moodify
    (name, mood, journal)  VALUES
    (%s, %s, %s) RETURNING *
    ''',
    (user.name, user.mood, user.journal))
    new_user = cursor.fetchone()
    connect.commit()
    return new_user

# # #user logs in their mood -- POST
# @app.post("/users/user_id", status_code=status.HTTP_201_CREATED)
# def log_mood(mood: Mood):
#     mood_dict = mood.model_dump()
#     mood_dict["user_id"] = len(all_users) + 1
#     all_users.append(mood_dict)
#     print(mood_dict)
#     return {"message": mood_dict}

# # Users log in their mood of the day (Ahmazing!!, good, meh, bad, awful) —- POST
	

# #user updates their mood
# @app.put("/users/{user_id}")
# def update_mood(user_id: int, mood: Mood):
#     for index, user in enumerate(all_users):
#         if user["user_id"] == user_id:
#             updated_user_mood = mood.model_dump()
#             updated_user_mood["id"] = user_id
#             all_users[index] = updated_user_mood
#             return {"message": f"User mood with id {user_id} updated successfully"}
#     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User id not found!")    

# #user deletes a mood
# @app.delete("/users/{user_id}",status_code=status.HTTP_204_NO_CONTENT)
# def delete_mood(user_id: int):
#     for user in all_users:
#         if user["user_id"] != user_id:
#             raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User {user_id} not found")
#         else:
#             all_users.remove(user)
#             return Response(status_code=status.HTTP_204_NO_CONTENT)
        

# """
# Design a Moodify api that lets users log in their mood
# once a day and optionally write a short journal entry
# #User sees their mood of the day -- GET
# #User sees their mood through the week - GET
# #GET - User sees their mood in between a certain time period 
# # (day, month, 3 months, 6 months, 1 year, custom, etc)
# #User updates their mood for today - PUT/PATCH
# #User log in????
# #Delete a mood for a certain date???
# )
# """
