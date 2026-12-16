# Document-Based Question Answering System Using RoBERTa

## 1. Project Overview

This project develops a deep learning-based Question Answering System that allows users to enter a document or passage and ask questions about its content.

The system uses a fine-tuned RoBERTa-base transformer model trained on the SQuAD 2.0 dataset. It extracts relevant answers from the supplied text through a Flask web application.

The main aim is to make finding information in documents easier and faster.

## 2. Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- RoBERTa-base
- SQuAD 2.0 dataset
- Flask
- HTML and CSS
- Google Colab
- GitHub

## 3. Project Structure

```text
Question_Answering_Project/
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
│       ├── tokenizer.json
│       ├── tokenizer_config.json
│       └── model.safetensors
│
└── templates/
    └── index.html
```

**Note:** The large `model.safetensors` file is not included in this GitHub repository. It must be obtained separately and placed inside `deployment/model/` before running the application.

## 4. Model Information

- Base model: RoBERTa-base
- Dataset: SQuAD 2.0
- Maximum sequence length: 384 tokens
- Sliding-window stride: 128 tokens
- Training epochs: 2
- Learning rate: 0.00002

The model achieved 67.65% Exact Match and 76.16% F1 on the recorded validation evaluation.

## 5. Application Features

- Accepts a document or text passage.
- Allows users to enter questions.
- Extracts answers from the supplied context.
- Supports longer documents using overlapping text windows.
- Displays predicted answers through a Flask web interface.

## 6. Installation and Running Instructions

### Step 1: Clone the repository

```bash
git clone https://github.com/sruthipullappagari25-svg/Question_Answering_Milestone3.git
```

### Step 2: Open the project folder

```bash
cd Question_Answering_Milestone3
```

### Step 3: Create a virtual environment (if needed)

```bash
python -m venv venv
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Add the model files

Place the exported model files, including `model.safetensors`, inside:

```text
deployment/model/
```

### Step 6: Run the Flask application

```bash
python app.py
```

### Step 7: Open the application

Visit the following address in your browser:

```text
http://127.0.0.1:5000
```

## 7. Testing

The application was tested locally using three additional examples that were not taken from the SQuAD 2.0 dataset.

| Test | Predicted answer |
|---|---|
| University example | 2022 |
| Environment example | Five |
| Technology example | Every 10 minutes |

All three answers matched the relevant information in their passages.

Additional testing, including notebook/application parity, invalid-input handling and laptop CPU prediction time, remains to be completed.

## 8. Limitations and Future Improvements

- Improve answer confidence reporting.
- Complete notebook and application parity testing.
- Test invalid and empty inputs.
- Measure prediction time on the laptop CPU.
- Host the model weights separately from GitHub.
- Deploy the application online for public access.

## 9. Conclusion

This project demonstrates how a fine-tuned transformer model can be integrated into a practical web application. It combines deep learning, natural language processing and Flask to provide a document-based question answering system.

## 10. References

- SQuAD 2.0 Dataset: https://huggingface.co/datasets/rajpurkar/squad_v2
- RoBERTa-base: https://huggingface.co/roberta-base
- Hugging Face Transformers: https://huggingface.co/docs/transformers
- Flask Documentation: https://flask.palletsprojects.com/

