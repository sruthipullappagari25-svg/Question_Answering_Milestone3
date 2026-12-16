from flask import Flask, render_template, request
from inference import answer_question

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    answer = None
    question = ""
    context = ""

    if request.method == "POST":
        question = request.form.get("question", "").strip()
        context = request.form.get("context", "").strip()

        if question and context:
            answer = answer_question(question, context)
        else:
            answer = "Please enter both a question and context."

    return render_template(
        "index.html",
        answer=answer,
        question=question,
        context=context
    )

if __name__ == "__main__":
    app.run(debug=True)
