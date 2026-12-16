# Document-Based Question Answering System Using Fine-Tuned RoBERTa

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

| Evaluation Metric |
