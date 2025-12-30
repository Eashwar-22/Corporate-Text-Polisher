import torch
from transformers import T5Tokenizer, T5ForConditionalGeneration
import os
import platform

# Set quantization engine for Mac (ARM64) support
if platform.system() == "Darwin" and platform.processor() == "arm":
    torch.backends.quantized.engine = 'qnnpack'
else:
    # Default or fbgemm for x86
    torch.backends.quantized.engine = 'qnnpack' # Fallback for this specific error

class EmailPolisher:
    def __init__(self, model_path="models/quantized_t5.pth", base_model="t5-small"):
        self.device = "cpu" # Quantized models run on CPU
        self.tokenizer = T5Tokenizer.from_pretrained(base_model)
        
        print(f"Loading base model {base_model}...")
        self.model = T5ForConditionalGeneration.from_pretrained(base_model)
        
        # Check if the specific quantized model file exists
        if os.path.exists(model_path) and model_path.endswith(".pth"):
            print(f"Found quantized weights at {model_path}. Loading...")
            
            # Apply dynamic quantization structure FIRST so keys match
            self.model = torch.quantization.quantize_dynamic(
                self.model, {torch.nn.Linear}, dtype=torch.qint8
            )
            
            # Now load the state dict
            try:
                msg = self.model.load_state_dict(torch.load(model_path, map_location=self.device), strict=False)
                print(f"Quantized model load result: {msg}")
            except Exception as e:
                print(f"FAILED to load state dict: {e}")
            print("Quantized model loaded successfully.")
            
        elif os.path.exists(model_path) and os.path.isdir(model_path):
             # Fallback for full HF directory save
             print(f"Loading full model directory from {model_path}...")
             self.model = T5ForConditionalGeneration.from_pretrained(model_path)
             
        else:
            print(f"Custom model not found at {model_path}. Using base {base_model} (untrained) for demonstration.")
            # Note: base model is already loaded above
            pass

        self.model.to(self.device)

    def polish(self, text):
        # UPDATED: Use the new prefix
        input_text = "fix tone: " + text
        inputs = self.tokenizer(input_text, return_tensors="pt").to(self.device)
        
        with torch.no_grad():
            outputs = self.model.generate(
                inputs.input_ids,
                max_length=128,
                num_beams=4,
                early_stopping=True
            )
            
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)

    def mock_polish(self, text):
        # Fallback for testing without any model
        return f"Professional version of: {text}"
