# Labsheet 04 - Fine-Tuning an LLM using LoRA/QLoRA

## Objective: Understand how PEFT is applied to a LLM to provide domain specific knowlege

```text
This pipeline is executed in Google colab

```

## What the pipeline include:

- Computer shop question answer dataset was created
- Fine tuned an instruction tuned LLM using LoRA
- Performance of predefined and fintuned models are compared

## GPU

![alt text](screenshots/image.png)

- Type : Tesla T4
- Memory : 14.56 GB

Why GPU useful for LLM?

- LLMs have millions of parameters and require large number of matrix multiplications.
- GPUs have the ability to compute thousands of operations simultaneously.
  GPU can reduce training time, enable larger batch sizes than CPU
  They can fit larger models into their memory
- Using GPU makes LoRA fine tuning faster.

## Dataset

- A custom dataset of 40 question and answer pairs were created including
  - product relevant, pricing, services provided related questions
- later the dataset was split to train and test
  - 32 expales - train
  - 8 examples - test

![alt text](screenshots/image-1.png)
![alt text](screenshots/image-2.png)

## Model selection

Qwen/Qwen2.5-0.5B-Instruct

Why is it suitable?

- COntains approximately 500M parameters
- Instruction tuned model designed for question answering
- Can be fine tuned with LoRA without exceeding GPU memory limit

| Proprety     | Value                 |
| ------------ | --------------------- |
| Model        | Qwen2.5-0.5B-Instruct |
| Parameters   | 494,032,768           |
| Architecture | Causal Language model |
| Train style  | Instruction tuned     |

![alt text](screenshots/image-3.png)

- Dataset is loaded into a hugging face dataset object

---

## Prompt formatting

- Convert every traininng example to conversation format
- Tokenizer's chat template used to generate formatted instruction data

![alt text](screenshots/image-4.png)

---

## LoRA Configuration

- PEFT was implemented using LoRA

![alt text](screenshots/image-5.png)
![alt text](screenshots/image-6.png)

- Only a small subset of parameters were trained
- This proves the efficiency of LoRA compared to full fine tuning

## Supervised fine tuning - SFT

- Fine tuning performed using Hugging face SFTTrainer
- Training loss:<br>

  ![alt text](screenshots/image-11.png)
  
- Stable reduction of loss indicates - model is successfully learning patterns

---

## Saving fine tuned mode

- LoRA adapter was saved seperately from base model
- Saved to: final_adapter

## Model evaluation

- Comparing original Qwen model and LoRA fine tuned Qwen model
- Both are evaluated i=using same i=unseen test questions

![alt text](screenshots/image-8.png)

## BLEU Score evaluation

- Bilingual Evaluation understudy was used to compare the generated answers with the reference answers

![alt text](screenshots/image-10.png)

- Fine tuned model - higher BLEU score
- Therefore, there is a better similarity between generated answers and reference answers of finetuned model than original model.

## Observation

- LoRA was able to reduce training parameter count
- Only 0.88% of parameters were updated during training
- Training loss steadily decreased
- Fine tuned model generated domain specific responses while original model generated more generalized answers
- BLEU score increased from 0.62 to 2.17 after training
- Some generated answers were factually incorrect. Could be due to limited dataset size
- Larger dataset and additional training epochs could improver performance more.

## Learning outcome

- To apply PEFT using LoRA
- Configure and train using SFTTrainer
- The strength and limiations of fine tuning
