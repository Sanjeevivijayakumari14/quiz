
from flask import Flask, render_template, request

app = Flask(__name__)

questions = [
    {
        "question": "What is Cloud Computing?",
        "options": [
            "Storing data only on a computer",
            "Delivery of computing services over the internet",
            "A programming language",
            "A database"
        ],
        "answer": "Delivery of computing services over the internet"
    },
    {
        "question": "Which company provides Google Cloud?",
        "options": [
            "Microsoft",
            "Amazon",
            "Google",
            "IBM"
        ],
        "answer": "Google"
    },
    {
        "question": "What does SaaS stand for?",
        "options": [
            "Software as a Service",
            "Storage as a System",
            "Security as a Software",
            "System as a Service"
        ],
        "answer": "Software as a Service"
    }
]

@app.route("/", methods=["GET", "POST"])
def quiz():

    if request.method == "POST":
        score = 0

        for i, question in enumerate(questions):
            selected = request.form.get(str(i))

            if selected == question["answer"]:
                score += 1

        total = len(questions)

        if score == total:
            feedback = "Excellent! Perfect score!"
        elif score >= 2:
            feedback = "Good job! Keep practising."
        else:
            feedback = "You need more practice."

        return render_template(
            "index.html",
            questions=questions,
            score=score,
            total=total,
            feedback=feedback
        )

    return render_template("index.html", questions=questions)


if __name__ == "__main__":
    app.run(debug=True)
