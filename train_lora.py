import argparse
import os
from datasets import load_dataset
from transformers import AutoTokenizer, AutoModelForCausalLM, TrainingArguments, Trainer
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
import torch

def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument('--model_name_or_path', type=str, required=True)
    p.add_argument('--dataset_path', type=str, required=True)
    p.add_argument('--output_dir', type=str, default='outputs/lora')
    p.add_argument('--num_train_epochs', type=int, default=1)
    p.add_argument('--per_device_train_batch_size', type=int, default=4)
    return p.parse_args()

def main():
    args = parse_args()
    tokenizer = AutoTokenizer.from_pretrained(args.model_name_or_path)
    model = AutoModelForCausalLM.from_pretrained(args.model_name_or_path, device_map='auto')

    # Simple dataset loader: expects jsonl with fields {"input":..., "output":...}
    ds = load_dataset('json', data_files={'train': args.dataset_path})['train']

    def preprocess(ex):
        text = ex['input'] + '\n' + ex.get('output', '')
        return tokenizer(text, truncation=True, max_length=1024)

    ds = ds.map(preprocess, batched=False)

    # Prepare LoRA config
    lora_config = LoraConfig(
        r=8,
        lora_alpha=32,
        target_modules=['q_proj', 'v_proj'],
        lora_dropout=0.05,
        bias='none',
        task_type='CAUSAL_LM'
    )

    model = prepare_model_for_kbit_training(model)
    model = get_peft_model(model, lora_config)

    training_args = TrainingArguments(
        output_dir=args.output_dir,
        num_train_epochs=args.num_train_epochs,
        per_device_train_batch_size=args.per_device_train_batch_size,
        logging_steps=10,
        fp16=True,
        save_total_limit=2
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=ds
    )

    trainer.train()
    model.save_pretrained(args.output_dir)

if __name__ == '__main__':
    main()
