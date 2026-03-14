from optimum.onnxruntime import ORTModelForFeatureExtraction
from transformers import AutoTokenizer

model_id = "sentence-transformers/all-MiniLM-L6-v2"

print("Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(model_id)

print("Exporting model to ONNX...")
model = ORTModelForFeatureExtraction.from_pretrained(
    model_id,
    export=True
)

model.save_pretrained("onnx_model")
tokenizer.save_pretrained("onnx_model")

print("Export complete! Files saved in ./onnx_model/")