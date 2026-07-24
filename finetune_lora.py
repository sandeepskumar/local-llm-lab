from transformers import AutoTokenizer, AutoModelForCausalLM, TrainingArguments, Trainer
from peft import LoraConfig, get_peft_model
from datasets import Dataset
import torch

model_name = "gpt2"
print("Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(model_name)
tokenizer.pad_token = tokenizer.eos_token

print("Loading model...")
model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.float32)
model = model.to("cpu")

lora_config = LoraConfig(
    r=8,
    lora_alpha=16,
    target_modules=["c_attn"],
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM"
)

model = get_peft_model(model, lora_config)
model.print_trainable_parameters()

with open("data/dbrs/input.txt", "r") as f:
    lines = [l.strip() for l in f.read().split("\n\n") if len(l.strip()) > 50]

print(f"Training samples: {len(lines):,}")

def tokenize(batch):
    tokens = tokenizer(
        batch["text"],
        truncation=True,
        max_length=128,
        padding="max_length"
    )
    tokens["labels"] = tokens["input_ids"].copy()
    return tokens

dataset = Dataset.from_dict({"text": lines[:3000]})
dataset = dataset.map(tokenize, batched=True, remove_columns=["text"])
dataset = dataset.train_test_split(test_size=0.1)

args = TrainingArguments(
    output_dir="out-lora",
    num_train_epochs=3,
    per_device_train_batch_size=4,
    learning_rate=2e-4,
    logging_steps=10,
    save_steps=200,
    fp16=False,
    no_cuda=True,
    use_mps_device=False,
    report_to="none"
)

trainer = Trainer(
    model=model,
    args=args,
    train_dataset=dataset["train"],
    eval_dataset=dataset["test"]
)

print("Starting LoRA fine-tuning...")
trainer.train()
model.save_pretrained("out-lora")
tokenizer.save_pretrained("out-lora")
print("Done. Model saved to out-lora/")
