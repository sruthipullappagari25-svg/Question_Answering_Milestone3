# Document-Based Question Answering System Using Fine-Tuned RoBERTa

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/sruthipullappagari25-svg/Question_Answering_Milestone3?quickstart=1)

## Quick Start: Run in GitHub Codespaces

Click the **Open in GitHub Codespaces** button above, then click **Create codespace**. No installation is needed on your computer.

When the Codespace opens, it will automatically:

1. Install Python, PyTorch (CPU) and the other requirements.
2. Download the trained model (`model.safetensors`) from the latest GitHub Release of this repository. If no release has the file yet, it uses the public `deepset/roberta-base-squad2` model instead, so the app still runs (answers then come from that model, not this project's fine-tuned weights).
3. Run `python app.py` in the terminal.
4. Open the question-answering web page in a new browser tab.

The first start takes a few minutes while packages and the model are downloaded. Later starts are much faster.

If the web page does not open by itself (for example, because your browser blocked the pop-up), open the **PORTS** tab at the bottom of the Codespace and click the globe icon next to port **5000**.

To start the app again manually, run this in the Codespace terminal:

```bash
bash .devcontainer/start.sh
```

## 1. Project Overview

This project focuses on developing a Document-Based Question Answering (QA) System using a fine-tuned RoBERTa model. The main purpose is to allow users to enter a document or passage, ask a question about its content, and receive an answer extracted from the provided text.

The system uses Natural Language Processing (NLP) and a transformer-based deep learning model to understand questions and identify relevant answers from documents.

A Flask web application provides a simple interface where users can enter their questions and context. The trained model is loaded locally from the project directory.

## 2. Project Objectives

The main objectives of this project are:

- To develop a document-based question-answering system.
- To fine-tune a pre-trained RoBERTa model for extractive question answering.
- To use the SQuAD 2.0 dataset for model training and evaluation.
- To understand how transformer models identify answers from text.
- To investigate the challenges of processing long documents.
- To implement sliding-window processing for longer passages.
- To develop a Flask-based web application.
- To measure the time taken by the model to generate an answer on a CPU.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyTorch | Deep learning framework |
| RoBERTa | Pre-trained transformer model |
| Transformers | Model loading and NLP processing |
| Flask | Web application development |
| HTML and CSS | User interface |
| SQuAD 2.0 | Question-answering dataset |
| Scikit-learn | Supporting evaluation and data processing |

## 4. Dataset Description

The project uses the SQuAD 2.0 (Stanford Question Answering Dataset) for training and evaluating the question-answering model.

The dataset contains questions based on passages of text. It also includes questions that cannot be answered using the provided passage. This helps the model learn when an answer is available and when it should identify that no answer is present.

The dataset supports the development of extractive question-answering systems, where answers are selected directly from the given context.

## 5. Model and Methodology

The project uses the pre-trained RoBERTa-base model, which is fine-tuned for extractive question answering.

The model receives two inputs:

- A question entered by the user.
- A context or document containing relevant information.

It processes the text and predicts the start and end positions of the answer within the context.

The main stages of the project are:

1. Dataset preparation and preprocessing.
2. Tokenisation of questions and context.
3. Fine-tuning the RoBERTa model.
4. Model evaluation using Exact Match (EM) and F1 score.
5. Testing long documents using sliding-window processing.
6. Integrating the trained model into a Flask application.

## 6. Model Configuration

The main model configuration used in the project is:

| Parameter | Value |
|---|---|
| Model | RoBERTa-base |
| Dataset | SQuAD 2.0 |
| Maximum sequence length | 384 |
| Document stride | 128 |
| Training epochs | 2 |
| Learning rate | 0.00002 |
| Model type | Extractive Question Answering |

## 7. Model Evaluation Results

The fine-tuned model was evaluated using Exact Match (EM) and F1 score.

| Evaluation Metric | Result |
|---|---:|
| Exact Match (EM) | 72.7% |
| F1 Score | 76.1% |

These results indicate that the model can identify relevant answers from the supplied context. Exact Match measures whether the predicted answer matches the expected answer, while the F1 score measures the overlap between the predicted and expected answers.

## 8. Long-Context Experiment

An important part of this project was investigating how the model handles longer documents.

The first experiment used only the first window of the document. This resulted in lower performance because relevant information could appear outside the first section.

The second experiment used sliding-window processing. This method divides longer documents into overlapping sections so that the model can examine more of the available text.

### Experimental Results

| Approach | Exact Match | F1 Score |
|---|---:|---:|
| First-window only | 5.6% | 8.2% |
| Sliding-window processing | 51.6% | 63.9% |

The results show that sliding-window processing improved the model's performance on longer documents by allowing it to examine additional sections of the context.

## 9. Web Application

A Flask web application was developed to make the question-answering system accessible through a browser.

The application allows users to:

- Enter a question.
- Paste a document or passage as context.
- Submit the information for processing.
- Receive an answer generated from the supplied context.
- View the CPU prediction time.

The application loads the trained RoBERTa model from the local project directory rather than requiring a separately hosted model.

## 10. Project Structure

The project is organised as follows:

```text
Question_Answering_Milestone3/
│
├── app.py
├── inference.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── .devcontainer/
│   ├── devcontainer.json
│   ├── setup.sh
│   ├── get_model.sh
│   └── start.sh
│
├── templates/
│   └── index.html
│
└── deployment/
    └── model/
        ├── config.json
        ├── meta.json
        ├── model.safetensors
        ├── tokenizer.json
        └── tokenizer_config.json
```

**Note:** The trained model files are stored locally and are not included in the GitHub repository. The `deployment/model/` folder must be populated separately before running the application.

## 11. Installation and Setup

### Step 1: Clone the repository

Open PowerShell and run:

```powershell
git clone https://github.com/sruthipullappagari25-svg/Question_Answering_Milestone3.git
```

### Step 2: Open the project folder

```powershell
cd Question_Answering_Milestone3
```

### Step 3: Create a virtual environment

```powershell
python -m venv venv
```

### Step 4: Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install the required packages

```powershell
pip install -r requirements.txt
```

## 12. Trained Model Setup

The trained RoBERTa model weights are not included in the GitHub repository because the `model.safetensors` file is large.

Before starting the application, obtain the trained model files and place all five files inside:

```text
deployment/model/
```

The folder must contain:

```text
deployment/
└── model/
    ├── config.json
    ├── meta.json
    ├── model.safetensors
    ├── tokenizer.json
    └── tokenizer_config.json
```

Make sure that the files are placed in the correct directory. The application expects to find the trained model at this location.

The model is loaded locally by the application. No model-hosting account or access token is required to run the application when the files are present.

### Model file for GitHub Codespaces

`config.json`, `meta.json`, `tokenizer.json` and `tokenizer_config.json` are already in the repository. Only `model.safetensors` is kept outside it.

For Codespaces, `model.safetensors` is attached to a GitHub Release of this repository. The Codespace downloads it automatically from:

```text
https://github.com/sruthipullappagari25-svg/Question_Answering_Milestone3/releases/latest/download/model.safetensors
```

To run locally, you can download the same file from that link and place it in `deployment/model/`.

## 13. Running the Application

After installing the dependencies and placing the model files in the correct folder, run:

```powershell
python app.py
```

The Flask application should start on:

```text
http://127.0.0.1:5000
```

Open this address in a web browser to access the question-answering interface.

Keep the PowerShell window open while using the application.

## 14. CPU Prediction Time

The application measures the time taken to process a question and generate an answer.

The timing is calculated using Python's `time.perf_counter()` function around the `answer_question()` function.

This measurement includes the processing performed by that function, such as tokenisation and model inference.

The system displays the measured time in seconds alongside the generated answer.

The recorded time can vary depending on the computer's processor, document length and processing requirements.

## 15. Testing and Validation

The system can be tested using different questions and passages to check whether it identifies the correct information.

Testing should include:

- Questions where the answer is clearly available in the context.
- Questions where the answer appears later in a longer document.
- Questions where the answer is not available in the supplied context.
- Different document lengths.
- Empty question or context inputs.

The results should be checked against the expected answers to evaluate the application's behaviour.

## 16. Limitations

Although the system provides a useful approach to document-based question answering, it has some limitations.

- The model may not always identify the correct answer when the context is unclear.
- Very long documents require additional processing.
- The system depends on the information provided by the user.
- CPU-based inference may take longer than GPU-based processing.
- The model may return an incorrect or incomplete answer in some situations.
- The trained model files must be supplied separately because they are not stored in the GitHub repository.

## 17. Future Improvements

Several improvements could be introduced in future versions:

- Improve answer extraction for longer documents.
- Optimise inference speed.
- Improve the handling of questions without answers.
- Support uploading documents directly instead of only pasting text.
- Improve the user interface.
- Explore additional evaluation methods and model improvements.

## 18. Conclusion

This project demonstrates how transformer-based deep learning can be used to develop a document-based question-answering system. By fine-tuning RoBERTa on the SQuAD 2.0 dataset, the system learns to identify relevant answers from supplied passages.

The long-context experiment also demonstrates the importance of sliding-window processing when working with larger documents. Finally, the Flask application provides a practical interface for testing the trained model locally.

Overall, the project combines NLP, deep learning and web application development to create a useful question-answering solution.

## 19. Repository

**GitHub Repository:**

https://github.com/sruthipullappagari25-svg/Question_Answering_Milestone3
