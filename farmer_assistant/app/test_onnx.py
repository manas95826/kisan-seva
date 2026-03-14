from optimum.onnxruntime import ORTModelForFeatureExtraction
from transformers import AutoTokenizer
import torch

model_path = "onnx_model"

tokenizer = AutoTokenizer.from_pretrained(model_path)
model = ORTModelForFeatureExtraction.from_pretrained(model_path)

inputs = tokenizer("Wheat leaf rust disease", return_tensors="pt")

outputs = model(**inputs)

print("Embedding shape:", outputs.last_hidden_state.shape)