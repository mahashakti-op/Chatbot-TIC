from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def career_match(course, goal):
    # Convert goal into embedding
    goal_embedding = model.encode(goal)

    # Convert topics into embeddings
    topic_embeddings = model.encode(course["topics"])

    # Calculate similarity
    similarities = util.cos_sim(goal_embedding, topic_embeddings)[0]

    # Take average similarity
    score = float(similarities.mean()) * 100

    return int(score)


# 1. VALUE SCORE
def calculate_value_score(course):
    score = 0

    # Price factor
    if course["price"] == 0:
        score += 30
    elif course["price"] < 2000:
        score += 20
    else:
        score += 10

    # Instructor rating
    score += course["instructor_rating"] * 10

    # Reviews count
    score += len(course["reviews"]) * 5

    return min(int(score), 100)


# 2. DEPTH ANALYSIS
def depth_analysis(topics):
    beginner = ["basics", "intro"]
    intermediate = ["regression", "classification"]
    advanced = ["deep learning", "deployment"]

    return {
        "Beginner": any(t in topics for t in beginner),
        "Intermediate": any(t in topics for t in intermediate),
        "Advanced": any(t in topics for t in advanced)
    }


# 3. OUTDATED DETECTION
def outdated_score(reviews):
    keywords = ["outdated", "old", "deprecated"]

    count = sum(any(k in r.lower() for k in keywords) for r in reviews)

    if count > 1:
        return "High"
    elif count == 1:
        return "Medium"
    return "Low"


# 4. CAREER MATCH
def career_match(course, goal):
    goal_skills = {
        "ai engineer": ["deep learning", "python", "neural networks"],
        "data scientist": ["regression", "statistics", "python"]
    }

    goal = goal.lower()

    if goal not in goal_skills:
        return 50

    skills = goal_skills[goal]
    match = sum(skill in course["topics"] for skill in skills)

    return int((match / len(skills)) * 100)


# 5. SIMILARITY (FOR RECOMMENDATION)
def recommend_courses(courses, selected_course):
    embeddings = model.encode([c["title"] for c in courses])
    selected_embedding = model.encode(selected_course["title"])

    similarities = util.cos_sim(selected_embedding, embeddings)[0]

    ranked = sorted(
        zip(courses, similarities),
        key=lambda x: x[1],
        reverse=True
    )

    return [course["title"] for course, _ in ranked[1:3]]


# 6. FIND COURSE
def find_course(courses, query):
    query = query.lower()

    # First try exact match
    for course in courses:
        if query in course["title"].lower():
            return course

    # Fallback: keyword match
    for course in courses:
        for word in query.split():
            if word in course["title"].lower():
                return course

    # Final fallback: return most relevant (first one)
    return courses[0]

