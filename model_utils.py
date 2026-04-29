import torch
from transformers import AutoTokenizer, AutoModel

def load_model(model_name):
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModel.from_pretrained(model_name)

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print("Using device:", device)

    if device == "cuda":
        model = model.half()

    model.to(device)
    model.eval()

    return tokenizer, model, device