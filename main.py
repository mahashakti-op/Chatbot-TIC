from fastapi import FastAPI
from pydantic import BaseModel
from data import courses
from analyzer import (
    calculate_value_score,
    depth_analysis,
    outdated_score,
    career_match,
    recommend_courses,
    find_course
)

app = FastAPI()


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {"message": "AI Course Chatbot Running 🚀"}


def chatbot_response(user_message):
    msg = user_message.lower()

    # BASIC CHAT
    msg = user_message.lower()
    words = msg.split()
    
    if "hi" in words or "hello" in words:
        return {"response": "Hello! 👋 I can analyze courses for you."}
    if "help" in words:
         return {"response": "Try: 'Machine Learning for AI Engineer'"}
    
    # TRY TO EXTRACT COURSE NAME
    course = find_course(courses, msg)

    # EXTRACT GOAL (simple heuristic)
    goal = "AI Engineer"
    if "data scientist" in msg:
        goal = "Data Scientist"
    elif "web developer" in msg:
        goal = "Web Developer"

    # ANALYSIS
    score = calculate_value_score(course)
    depth = depth_analysis(course["topics"])
    outdated = outdated_score(course["reviews"])
    match = career_match(course, goal)
    recommendations = recommend_courses(courses, course)

    # RESPONSE
    return {
        "response": f"""
📘 Course: {course['title']}
🏫 Platform: {course['platform']}

⭐ Value Score: {score}/100

📊 Depth:
Beginner: {depth['Beginner']}
Intermediate: {depth['Intermediate']}
Advanced: {depth['Advanced']}

⚠️ Outdated Risk: {outdated}

🎯 Career Match ({goal}): {match}%

💡 Better Alternatives:
- {recommendations[0]}
- {recommendations[1]}
"""
    }


@app.post("/chat")
def chat(request: ChatRequest):
    return chatbot_response(request.message)