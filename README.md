Document-Based Question Answering System Using Fine-Tuned RoBERTa
1. Project Overview
This project implements a document-based Question Answering (QA) system
using a fine-tuned RoBERTa-base model. Users provide a document or
passage, enter a question, and receive an answer predicted from the
supplied context.

The application uses Python and PyTorch for model inference and Flask to
provide a web interface. The model is loaded from the project's local
deployment/model/ directory. No external model-hosting account or
access token is required to run the application.
2. Project Objectives
- Fine-tune a pre-trained RoBERTa-base model for extractive question
  answering.
- Use the SQuAD 2.0 dataset for model development and evaluation.
- Process longer contexts using a sliding-window approach.
- Predict answer spans from user-provided documents.
- Build a simple web interface using Flask.
- Measure and display CPU prediction time.
3. Technologies
  Technology             Purpose
  Python                 Main programming language
PyTorch                Deep-learning framework and model inference
RoBERTa-base           Question-answering model architecture
Transformers library   Model and tokenizer implementation
SQuAD 2.0              Question-answering dataset
Flask                  Web application framework
HTML and CSS           User interface
Git and GitHub         Version control and source-code storage
4. Dataset
The project uses the SQuAD 2.0 dataset, which contains questions,
context passages and answer information. It also includes questions that
cannot be answered from the supplied context.

Dataset information: https://huggingface.co/datasets/rajpurkar/squad_v2

The dataset was used to train and evaluate the extractive
question-answering model.
5. Model and Approach
The system uses a fine-tuned RoBERTa-base model. It receives a question
and its context and predicts the start and end positions of the answer
within that context.

For longer contexts, a sliding-window approach processes overlapping
sections of text. A threshold is also used to support the model's
decision when no suitable answer is found.

The trained model and tokenizer files are loaded locally from
deployment/model/.
6. Evaluation Results
The recorded held-out evaluation results are:

  Metric               Result
  Exact Match (EM)      72.7%
F1-score              76.1%
Long-context experiment
  Approach              Exact Match   F1-score
  First window only            5.6%       8.2%
Sliding windows             51.6%      63.9%

These figures are the recorded results from the project experiments.
They should not be interpreted as a guarantee of performance on every
new document.
7. Application Features
- Input a document or passage.
- Enter a question about the supplied context.
- Generate an extractive answer using the fine-tuned model.
- Display CPU prediction time in seconds.
- Validate that both the question and context have been entered.
- Use a browser-based interface built with Flask, HTML and CSS.
8. Project Structure
Question_Answering_Milestone3/
│
├── app.py
├── inference.py
├── requirements.txt
├── .gitignore
│
├── deployment/
│   └── model/
│       ├── config.json
│       ├── meta.json
│       ├── model.safetensors
│       ├── tokenizer.json
│       └── tokenizer_config.json
│
└── templates/
    └── index.html
Model file note: model.safetensors is approximately 496 MB and is
intentionally excluded from the GitHub repository. The model files must
be supplied separately and placed in deployment/model/ before running
the application.
9. Installation and Local Setup

Step 1: Clone the repository
git clone https://github.com/sruthipullappagari25-svg/Question_Answering_Milestone3.git

Step 2: Open the project directory
cd Question_Answering_Milestone3

Step 3: Create a virtual environment
python -m venv venv

Step 4: Activate the virtual environment
.\venv\Scripts\Activate.ps1

Step 5: Install dependencies
pip install -r requirements.txt

Step 6: Add the trained model files
Place the five required model files in:
deployment/model/
Check that the folder contains config.json, meta.json,
model.safetensors, tokenizer.json and tokenizer_config.json.

Step 7: Run the application
python app.py

Step 8: Open the application
Open this address in your browser:

http://127.0.0.1:5000

The Flask application will be available locally while the server process
is running.

10. CPU Prediction Timing
The Flask route measures the duration of the answer_question()
function using Python's time.perf_counter(). The elapsed time is
passed to the web page and displayed in seconds to three decimal places.

The measurement covers the work performed inside the answer function,
including tokenization and model inference. It is therefore an
end-to-end function timing, not a model-forward-pass-only measurement.

The local test environment reported CUDA available: False, so
inference runs on the CPU. Prediction time can vary with the computer,
context length and system workload. Record the actual measured value
from a test run in the project report; no fixed timing value is claimed
here.
11. Testing
The project has been tried with unseen sample contexts, including:
  Test context            Question                Expected answer
  Greenfield University   When did the university 2022
open its new science
building?               

  Brookdale electric bus  How many routes did it  Five
initially serve?        
Northbridge device      How frequently did it   Every 10 minutes
record readings?
Record the actual predicted answers and CPU times from your own test
runs. Additional parity checks between notebook and application outputs,
and invalid-input tests, should only be marked complete after their
results have been captured.
12. Limitations
- The model answers using the context supplied by the user.
- Unclear, incomplete or very long contexts can affect answer quality
  and processing time.
- The model may return an incorrect answer or fail to identify an
  answer.
- The trained model weights are not included in the GitHub repository
  because of their file size.
- The application currently accepts text pasted into the input fields;
  document-file upload support is not included in this version.
13. Future Improvements
- Add PDF and text-file upload support.
- Improve handling of very long documents.
- Carry out additional tests across different document types.
- Explore ways to reduce CPU inference time.
- Deploy the Flask application on a hosting service that supports the
  model's storage and memory requirements.
14. Conclusion
This project demonstrates how a fine-tuned RoBERTa model can be used to
build a document-based question-answering application. By combining a
locally stored model with a Flask interface, users can provide a
passage, ask a question and receive a predicted answer. The CPU timing
display also provides a practical measurement of the time taken by the
answer-generation function.
15. Repository
GitHub repository:

https://github.com/sruthipullappagari25-svg/Question_Answering_Milestone3
