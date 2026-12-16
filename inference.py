from pathlib import Path
import json
import torch
from transformers import AutoTokenizer, AutoModelForQuestionAnswering

MODEL_DIR = Path(__file__).parent / "deployment" / "model"

with open(MODEL_DIR / "meta.json", "r", encoding="utf-8") as f:
    metadata = json.load(f)

THRESHOLD = float(metadata["threshold"])
MAX_LEN = 384
STRIDE = 128

tokenizer = AutoTokenizer.from_pretrained(str(MODEL_DIR))
model = AutoModelForQuestionAnswering.from_pretrained(str(MODEL_DIR))

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)
model.eval()



def answer_question(question, context):
    if not question.strip() or not context.strip():
        return "Please enter both a question and context."

    encodings = tokenizer(
        question,
        context,
        max_length=MAX_LEN,
        stride=STRIDE,
        truncation="only_second",
        return_overflowing_tokens=True,
        return_offsets_mapping=True,
        padding="max_length",
        return_tensors="pt"
    )

    best_answer = ""
    best_score = float("-inf")
    best_null_score = float("-inf")

    for i in range(encodings["input_ids"].shape[0]):
        input_ids = encodings["input_ids"][i].unsqueeze(0).to(device)
        attention_mask = encodings["attention_mask"][i].unsqueeze(0).to(device)

        with torch.no_grad():
            outputs = model(
                input_ids=input_ids,
                attention_mask=attention_mask
            )

        start_logits = outputs.start_logits[0]
        end_logits = outputs.end_logits[0]

        cls_index = tokenizer.cls_token_id
        cls_positions = (input_ids[0] == cls_index).nonzero(as_tuple=True)[0]
        cls_position = cls_positions[0].item() if len(cls_positions) else 0

        null_score = (
            start_logits[cls_position].item()
            + end_logits[cls_position].item()
        )
        best_null_score = max(best_null_score, null_score)

        offsets = encodings["offset_mapping"][i]
        sequence_ids = encodings.sequence_ids(i)

        start_probs = torch.softmax(start_logits, dim=-1)
        end_probs = torch.softmax(end_logits, dim=-1)

        start_indexes = torch.topk(start_probs, 20).indices.tolist()
        end_indexes = torch.topk(end_probs, 20).indices.tolist()

        for start_index in start_indexes:
            for end_index in end_indexes:
                if start_index > end_index:
                    continue
                if end_index - start_index > 30:
                    continue
                if sequence_ids[start_index] != 1:
                    continue
                if sequence_ids[end_index] != 1:
                    continue

                start_offset = offsets[start_index]
                end_offset = offsets[end_index]

                if start_offset is None or end_offset is None:
                    continue

                score = (
                    start_logits[start_index].item()
                    + end_logits[end_index].item()
                )

                if score > best_score:
                    best_score = score
                    best_answer = context[
                        start_offset[0]:end_offset[1]
                    ]

    if not best_answer or best_null_score - best_score > THRESHOLD:
        return "NO ANSWER"

    return best_answer


if __name__ == "__main__":
    print("Question Answering model is ready.")

