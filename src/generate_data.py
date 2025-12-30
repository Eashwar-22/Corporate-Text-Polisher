import pandas as pd
import random
import time
import os
import json

# Placeholder for actual API call if users want to scale up
def generate_pair_dummy():
    # In a real scenario, this would call an LLM API
    # For now, we return random choices from a pre-defined list to simulate "generation"
    # if the user runs this script without an API key or setup.
    angry_phrases = [
        "This code is absolute garbage.",
        "Why didn't you finish this yesterday?",
        "This meeting is a waste of my time.",
        "Fix this mess now.",
        "I don't care about your excuses.",
        "This design is ugly."
    ]
    polite_phrases = [
        "The current implementation could be improved.",
        "Could you please explain the delay?",
        "I believe we could optimize our meeting agenda.",
        "Please address these issues at your earliest convenience.",
        "I would appreciate a focus on solutions rather than reasons.",
        "The design could benefit from some aesthetic refinements."
    ]
    idx = random.randint(0, len(angry_phrases) - 1)
    return angry_phrases[idx], polite_phrases[idx]

def generate_dataset(num_samples=50, output_file="data/dataset.csv"):
    print(f"Generating {num_samples} samples...")
    
    # In a real implementation with an API, we would loop and call the API here.
    # Since we are providing a bootstrap dataset, we will just warn the user.
    print("NOTE: This script currently uses a placeholder generator. To use a real LLM, uncomment/implement the API call logic.")
    
    data = []
    seen_inputs = set()
    
    # Generate some dummy data for structure testing
    for _ in range(num_samples):
        input_text, target_text = generate_pair_dummy()
        if input_text not in seen_inputs:
             data.append({"input_text": input_text, "target_text": target_text})
             seen_inputs.add(input_text)
    
    df = pd.DataFrame(data)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    df.to_csv(output_file, index=False)
    print(f"Dataset saved to {output_file}")

if __name__ == "__main__":
    generate_dataset()
