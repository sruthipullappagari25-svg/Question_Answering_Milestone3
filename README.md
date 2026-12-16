# Document-Based Question Answering System Using Fine-Tuned RoBERTa

## 1. Project Overview

This project develops a document-based Question Answering (QA) system using a fine-tuned RoBERTa language model. The system allows users to provide a document or passage, enter a question, and receive an answer based on the information available in the supplied text.

The application is developed using Python, PyTorch, Hugging Face Transformers and Flask. A simple web interface allows users to interact with the trained model.

The main aim is to make information retrieval from documents easier and faster without requiring users to read the entire document manually.

## 2. Project Objectives

- Develop an extractive Question Answering system using RoBERTa.
- Fine-tune a pre-trained language model using the SQuAD 2.0 dataset.
- Handle long documents using a sliding-window approach.
- Identify relevant answers from user-provided context.
- Develop a user-friendly Flask web application.
- Measure CPU prediction time during answer generation.
- Evaluate the model using Exact Match (EM) and F1-score.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyTorch | Deep learning framework |
| RoBERTa-base | Pre-trained language model |
| Hugging Face Transformers | Model training and inference |
| SQuAD 2.0 | Question answering dataset |
| Flask | Web application framework |
| HTML and CSS | Front-end interface |
| PowerShell | Local project execution |
| Git and GitHub | Version control and project storage |

## 4. Dataset

The project uses the SQuAD 2.0 dataset.

Dataset: https://huggingface.co/datasets/rajpurkar/squad_v2

SQuAD 2.0 contains questions, context passages and answer information. It also includes questions that cannot be answered from the supplied context.

The dataset was used to fine-tune the RoBERTa model for extractive question answering.

## 5. Model Architecture

The system uses the fine-tuned RoBERTa-base model.

The model processes the question and document context together and predicts the most relevant answer span.

For longer documents, a sliding-window approach is used to process different sections of the context.

The application also uses a threshold to handle questions where no suitable answer is found.

## 6. Model Evaluation Results

The following results were obtained during model evaluation:

| Evaluation Metric | Result |
|---|---:|
| Exact Match (EM) | 72.7% |
| F1-score | 76.1% |

These results represent the held-out evaluation using the selected threshold.

### Long Document Experiment

| Approach | Exact Match | F1-score |
|---|---:|---:|
| First-window only | 5.6% | 
