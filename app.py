from flask import Flask, render_template, request
import json

app = Flask(__name__)

# Load career data from JSON file
with open("data/careers.json") as f:
    career_data = json.load(f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():

    name = request.form.get("name")
    interest = request.form.get("interest")

    programming = request.form.get("programming")
    analysis = request.form.get("analysis")
    business = request.form.get("business")

    # New questions
    problem_solving = request.form.get("problem_solving")
    statistics = request.form.get("statistics")
    datasets = request.form.get("datasets")
    ai_interest = request.form.get("ai_interest")
    decision = request.form.get("decision")
    visualization = request.form.get("visualization")
    coding = request.form.get("coding")

    ai_score = 0
    data_score = 0
    business_score = 0

    # Interest based scoring
    if interest == "AI":
        ai_score += 2
    elif interest == "Data":
        data_score += 2
    elif interest == "Business":
        business_score += 2

    # Original question scoring
    if programming == "yes":
        ai_score += 2

    if analysis == "yes":
        data_score += 2

    if business == "yes":
        business_score += 2

    # New question scoring
    if problem_solving == "yes":
        ai_score += 1

    if statistics == "yes":
        data_score += 1

    if datasets == "yes":
        data_score += 1

    if ai_interest == "yes":
        ai_score += 1

    if decision == "yes":
        business_score += 1

    if visualization == "yes":
        data_score += 1

    if coding == "yes":
        ai_score += 1

    # Decide career
    if ai_score > data_score and ai_score > business_score:
        career = "AI Engineer"

    elif data_score > ai_score and data_score > business_score:
        career = "Data Analyst"

    else:
        career = "Business Analyst"

    # Get data from JSON dataset
    skills = career_data[career]["skills"]
    tools = career_data[career]["tools"]
    roadmap = career_data[career]["roadmap"]   # NEW LINE

    # Calculate confidence percentage
    total_score = ai_score + data_score + business_score

    if career == "AI Engineer":
        confidence = round((ai_score / total_score) * 100)

    elif career == "Data Analyst":
        confidence = round((data_score / total_score) * 100)

    else:
        confidence = round((business_score / total_score) * 100)

    # Send data to result page
    return render_template(
        "result.html",
        name=name,
        career=career,
        skills=skills,
        tools=tools,
        roadmap=roadmap,   # NEW
        ai_score=ai_score,
        data_score=data_score,
        business_score=business_score,
        confidence=confidence
    )

if __name__ == "__main__":
    app.run(debug=True)