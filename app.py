from flask import Flask, render_template, request

app = Flask(__name__)

jobs = {
    "typing": ["Data Entry", "Content Writing"],
    "english": ["Call Support", "Customer Care"],
    "computer": ["Office Assistant", "Online Work"],
    "driving": ["Delivery Job", "Driver"]
}

@app.route("/", methods=["GET", "POST"])
def home():
    matched_jobs = []

    if request.method == "POST":
        skills = request.form["skills"].lower().split(",")

        for skill in skills:
            skill = skill.strip()
            if skill in jobs:
                matched_jobs.extend(jobs[skill])

    return render_template("index.html", jobs=set(matched_jobs))

if __name__ == "__main__":
    app.run(debug = True)