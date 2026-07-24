from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import torch

print("Loading...")
tokenizer = AutoTokenizer.from_pretrained("gpt2")
tokenizer.pad_token = tokenizer.eos_token
model = AutoModelForCausalLM.from_pretrained("gpt2")
model.eval()

generator = pipeline("text-generation", model=model, tokenizer=tokenizer)

prompts = [
    "Morningstar DBRS assigns a credit rating of",
    "Fitch downgrades",
    "The outlook was revised to Negative due to",
]

for prompt in prompts:
    result = generator(prompt, max_new_tokens=80, temperature=0.8, do_sample=True)
    print(f"\nPrompt: {prompt}")
    print(result[0]["generated_text"])
    print("-" * 60)
