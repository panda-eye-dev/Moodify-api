from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel
from typing import Optional
import uvicorn
import httpx

app = FastAPI()

all_users = [
    {"Mood": "Happy", "Journal": "I am very very happy today"}
]
class Mood(BaseModel):
    Mood: str
    journal: Optional[str]

@app.get("/users")
async def root():
    return {"data": all_users}

#user logs in their mood -- POST
@app.post("/users", status_code=status.HTTP_201_CREATED)
def log_mood(mood: Mood):
    mood_dict = mood.model_dump()
    all_users.append(mood_dict)
    print(mood_dict)
    return {"message": mood_dict}

"""
Design a Moodify api that lets users log in their mood
once a day and optionally write a short journal entry
#User sees their mood of the day -- GET
#User sees their mood through the week - GET
#GET - User sees their mood in between a certain time period 
# (day, month, 3 months, 6 months, 1 year, custom, etc)
#User updates their mood for today - PUT/PATCH
#User log in????
#Delete a mood for a certain date???
)
"""
