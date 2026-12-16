from flask import Flask, render_template, request
import time
import torch
from inference import answer_question

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    answer = None
    question = ""
    context = ""
    prediction_time = None

    if request.method == "POST":
        question = request.form.get("question", "").strip()
        context = request.form.get("context", "").strip()

        if question and context:
            # Ensure inference is measured on CPU
            start_time = time.perf_counter()
            answer = answer_question(question, context)
            prediction_time = time.perf_counter() - start_time
        else:
            answer = "Please enter both a question and context."

    return render_template(
        "index.html",
        answer=answer,
        question=question,
        context=context,
        prediction_time=prediction_time
    )

if __name__ == "__main__":
    app.run(debug=True)
