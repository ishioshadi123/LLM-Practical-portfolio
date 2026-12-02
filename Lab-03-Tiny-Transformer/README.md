# Labsheet 03 - Developing a Tiny Transformer Language Model

## Objective: Understand how transformer based kanguage models are built & trained from scratch

```text
This pipeline is executed in Colab

```

## What the pipeline include:

Character level language modeling using TinyStories dataset (subset of 20,000). Implemented transformer architecture , training next token predicition and evaluationg it

Later different model configyrations were analyzed.

## Dataset

- Dataset loaded from hugging face
- Loaded 20,000 subset stories
  ![alt text](screenshots/image.png)
- This is the story length distribution histogram

  ![alt text](screenshots/image-1.png)

| Metric         | Value       |
| -------------- | ----------- |
| Storie loaded  | 20,000      |
| Shortest story | 205 char    |
| Longest story  | 4540 char   |
| Avg length     | 894.55 char |

---

## Preprocessing

- Character level tokenization was implemented
- Combined stories as training text and validation text
- Extracted unique characters
- Built vocabluary mapping
  - string to index
  - index to string
- Defined encode and decode functions

![alt text](screenshots/image-2.png)

- vocab size - 97 unique char
- An encoded and the respective decode sample is given in above image

---

# Baeline model

- config:
  - block size - 64
  - batch size - 32

- Custom transformer architecture was built including - token embedding - positional embedding - multi head self attention - causal attentin mask - feed forward NN - residual connectioin - layer normalize - output layer
  ![alt text](screenshots/image-3.png)

## Architecture

| Parameter                   | Value   |
| --------------------------- | ------- |
| context window (block_size) | 64      |
| embedding dim               | 64      |
| attention heads             | 2       |
| transformer layers          | 2       |
| feed forward dimensions     | 256     |
| sample size                 | 20000   |
| trainable parameters        | 116,577 |

---

## Model initializarion

Configuration:

- Optmizer - AdamW
- Learning rate - 0.001
- Loss function - Cross entropy loss

![alt text](screenshots/image-4.png)

---

## Model training

- Trained using next chharacter prediction
- Training config:
  - epochs - 30
  - steps per epoch - 100
  - evaluation batches - 30

- Included:
  - forward propagation
  - cross entropy loss calculating
  - backpropagation
  - Adamw updating parameters

![alt text](screenshots/image-5.png)

- Training loss reduces with epochs
- Validation loss also decreased
- No signs of overfit

Below is the training and validation loss curve
![alt text](screenshots/image-6.png)

---

## Model evaluation

- Evaluated using : validation loss & perplexity

![alt text](screenshots/image-7.png)

- Lower validation loss --> better next token prediction
- 4.10 Perplexity --> model learned character level language patterns

---

## Story generation

Trained model was using to generate output by inputing a prompt

- Prompt : Once upon a time
- Output :

```text
Once upon a time, there was a big her a big it wo little girl the back. They were you was a said, "It's a on the the is mom a wanted that it sa got the said, let's a little so she day said, "That it down to the feelt came flowed the was a looked and help and that her to picked and that started and the stopped to he..
```

- Model learned basic language patterns
- Output is not grammatically perfect

---

# Experiment with model settings

Seperate function was created to make it easier experiment with different configuration. It include: - training - evaluation - genaration

### Experiment 01

![alt text](screenshots/image-8.png)

#### Output:

```text
Epoch 01/30 | train=2.9672 | val=2.5016
Epoch 02/30 | train=2.4417 | val=2.3508
Epoch 03/30 | train=2.3393 | val=2.2340
Epoch 04/30 | train=2.2357 | val=2.1259
Epoch 05/30 | train=2.1471 | val=2.0372
Epoch 06/30 | train=2.0803 | val=1.9452
Epoch 07/30 | train=2.0137 | val=1.8913
Epoch 08/30 | train=1.9661 | val=1.8320
Epoch 09/30 | train=1.9245 | val=1.7909
Epoch 10/30 | train=1.8960 | val=1.7594
Epoch 11/30 | train=1.8632 | val=1.7099
Epoch 12/30 | train=1.8368 | val=1.6770
Epoch 13/30 | train=1.8101 | val=1.6664
Epoch 14/30 | train=1.7931 | val=1.6549
Epoch 15/30 | train=1.7639 | val=1.6223
Epoch 16/30 | train=1.7563 | val=1.6084
Epoch 17/30 | train=1.7328 | val=1.6022
Epoch 18/30 | train=1.7273 | val=1.5891
Epoch 19/30 | train=1.7115 | val=1.5641
Epoch 20/30 | train=1.7016 | val=1.5486
Epoch 21/30 | train=1.6880 | val=1.5205
Epoch 22/30 | train=1.6784 | val=1.5213
Epoch 23/30 | train=1.6728 | val=1.5223
Epoch 24/30 | train=1.6588 | val=1.5105
Epoch 25/30 | train=1.6485 | val=1.4938
Epoch 26/30 | train=1.6357 | val=1.4900
Epoch 27/30 | train=1.6313 | val=1.4955
Epoch 28/30 | train=1.6284 | val=1.4823
Epoch 29/30 | train=1.6250 | val=1.4838
Epoch 30/30 | train=1.6161 | val=1.4663

============================================================
Experiment Summary
============================================================
Train Loss:      1.6161
Validation Loss: 1.4663
Perplexity:      4.3333
Parameters:      83,553

Generated Sample:

Once upon a time pup and the sorry and she wanted to hom small nise that saw the the that of the was looked the big and said the for on the day down in took they care
```

### Experiment 02

![alt text](screenshots/image-9.png)

#### Output:

```text
Epoch 01/30 | train=2.9653 | val=2.5061
Epoch 02/30 | train=2.4577 | val=2.3796
Epoch 03/30 | train=2.3826 | val=2.3252
Epoch 04/30 | train=2.3376 | val=2.2800
Epoch 05/30 | train=2.2863 | val=2.2093
Epoch 06/30 | train=2.2264 | val=2.1440
Epoch 07/30 | train=2.1598 | val=2.0533
Epoch 08/30 | train=2.0864 | val=1.9696
Epoch 09/30 | train=2.0195 | val=1.8972
Epoch 10/30 | train=1.9697 | val=1.8413
Epoch 11/30 | train=1.9275 | val=1.7992
Epoch 12/30 | train=1.8926 | val=1.7671
Epoch 13/30 | train=1.8655 | val=1.7364
Epoch 14/30 | train=1.8363 | val=1.7238
Epoch 15/30 | train=1.8108 | val=1.6703
Epoch 16/30 | train=1.7970 | val=1.6574
Epoch 17/30 | train=1.7724 | val=1.6416
Epoch 18/30 | train=1.7510 | val=1.5987
Epoch 19/30 | train=1.7392 | val=1.5813
Epoch 20/30 | train=1.7173 | val=1.5699
Epoch 21/30 | train=1.7058 | val=1.5545
Epoch 22/30 | train=1.6872 | val=1.5445
Epoch 23/30 | train=1.6768 | val=1.5138
Epoch 24/30 | train=1.6655 | val=1.5104
Epoch 25/30 | train=1.6532 | val=1.5069
Epoch 26/30 | train=1.6488 | val=1.5076
Epoch 27/30 | train=1.6329 | val=1.4863
Epoch 28/30 | train=1.6348 | val=1.4580
Epoch 29/30 | train=1.6231 | val=1.4647
Epoch 30/30 | train=1.6182 | val=1.4598

============================================================
Experiment Summary
============================================================
Train Loss:      1.6182
Validation Loss: 1.4598
Perplexity:      4.3051
Parameters:      87,649

Generated sample

Once upon a time, the a box dog. They day on of the sto bown the could of happy happy. They day and for many and dog a bout help and wave. She she said, "We to boy on
```

### Experiment 03

![alt text](screenshots/image-10.png)

#### Output:

```text
Epoch 01/30 | train=2.6222 | val=2.3405
Epoch 02/30 | train=2.3129 | val=2.2097
Epoch 03/30 | train=2.1381 | val=1.9586
Epoch 04/30 | train=1.9566 | val=1.7986
Epoch 05/30 | train=1.8373 | val=1.6850
Epoch 06/30 | train=1.7508 | val=1.5920
Epoch 07/30 | train=1.6828 | val=1.5249
Epoch 08/30 | train=1.6277 | val=1.4678
Epoch 09/30 | train=1.5808 | val=1.4314
Epoch 10/30 | train=1.5470 | val=1.3994
Epoch 11/30 | train=1.5212 | val=1.3749
Epoch 12/30 | train=1.4948 | val=1.3492
Epoch 13/30 | train=1.4770 | val=1.3254
Epoch 14/30 | train=1.4521 | val=1.3058
Epoch 15/30 | train=1.4313 | val=1.2908
Epoch 16/30 | train=1.4168 | val=1.2771
Epoch 17/30 | train=1.4007 | val=1.2627
Epoch 18/30 | train=1.3885 | val=1.2445
Epoch 19/30 | train=1.3682 | val=1.2468
Epoch 20/30 | train=1.3645 | val=1.2301
Epoch 21/30 | train=1.3556 | val=1.2170
Epoch 22/30 | train=1.3373 | val=1.2070
Epoch 23/30 | train=1.3253 | val=1.1695
Epoch 24/30 | train=1.3195 | val=1.1729
Epoch 25/30 | train=1.3116 | val=1.1786
Epoch 26/30 | train=1.3081 | val=1.1694
Epoch 27/30 | train=1.3012 | val=1.1457
Epoch 28/30 | train=1.2972 | val=1.1640
Epoch 29/30 | train=1.2862 | val=1.1363
Epoch 30/30 | train=1.2802 | val=1.1353

============================================================
Experiment Summary
============================================================
Train Loss:      1.2802
Validation Loss: 1.1353
Perplexity:      3.1122
Parameters:      437,857

Generated sample

Once upon a time, there was a big big him. He took at her beautiful and saw a big baffer to the right always and tree came to fix. She said, "We're you can toys, I pl
```

### Experiment 04

![alt text](screenshots/image-11.png)

#### Output:

```text
Epoch 01/30 | train=2.5957 | val=2.3166
Epoch 02/30 | train=2.2719 | val=2.1277
Epoch 03/30 | train=2.0368 | val=1.8374
Epoch 04/30 | train=1.8400 | val=1.6508
Epoch 05/30 | train=1.7015 | val=1.5429
Epoch 06/30 | train=1.6135 | val=1.4796
Epoch 07/30 | train=1.5434 | val=1.3893
Epoch 08/30 | train=1.4866 | val=1.3454
Epoch 09/30 | train=1.4523 | val=1.2960
Epoch 10/30 | train=1.4150 | val=1.2637
Epoch 11/30 | train=1.3859 | val=1.2461
Epoch 12/30 | train=1.3590 | val=1.2129
Epoch 13/30 | train=1.3452 | val=1.2012
Epoch 14/30 | train=1.3153 | val=1.1793
Epoch 15/30 | train=1.2998 | val=1.1773
Epoch 16/30 | train=1.2879 | val=1.1417
Epoch 17/30 | train=1.2742 | val=1.1420
Epoch 18/30 | train=1.2666 | val=1.1288
Epoch 19/30 | train=1.2529 | val=1.1221
Epoch 20/30 | train=1.2410 | val=1.1083
Epoch 21/30 | train=1.2325 | val=1.1024
Epoch 22/30 | train=1.2219 | val=1.0936
Epoch 23/30 | train=1.2195 | val=1.0863
Epoch 24/30 | train=1.2007 | val=1.0819
Epoch 25/30 | train=1.1996 | val=1.0694
Epoch 26/30 | train=1.1869 | val=1.0591
Epoch 27/30 | train=1.1857 | val=1.0616
Epoch 28/30 | train=1.1850 | val=1.0563
Epoch 29/30 | train=1.1779 | val=1.0536
Epoch 30/30 | train=1.1600 | val=1.0382

============================================================
Experiment Summary
============================================================
Train Loss:      1.1600
Validation Loss: 1.0382
Perplexity:      2.8240
Parameters:      834,401

Generated sample

Once upon a time, there was a little girl named Lily. She loved to stop and she wanted to make it around the sky. She loved to drive and her mom took a little time th
```

```text
For individual comparison of the above 4 experimenrs refer the markdowns mentioned at the bottom of the relevant notebook
```

## Comaprison

| Model        | Validation Loss | Perplexity |
| ------------ | --------------- | ---------- |
| Baseline     | 1.4099          | 4.0954     |
| Experiment 1 | 1.4663          | 4.3333     |
| Experiment 2 | 1.4598          | 4.3051     |
| Experiment 3 | 1.1353          | 3.1122     |
| Experiment 4 | 1.0382          | 2.8240     |

- Increased model capacity lead to performance and generated text improvement.
- Best performing model is from experiment 4

## Saving best model

Best performing model (experiment 4) was saved in a checkpoint allowing to be reloaded.
![alt text](screenshots/image-12.png)


## Gradio chat output
![alt text](screenshots/gradio_output.png)


## Transformer mechanism used:

### Positional embedding

provide information about token order

### Layer normalization

improve training stability & convergence

### Residual connection

maintaing gradient flow and deeper architecture

### AdamW

efficient optimization of parameters reducing overfit via weight decay

### Larger context window/Block size

128 blocksize allowed utilization of longer contexual information

### Increased model capcity

larger embedding size and extra transformer layers, improved learning and generation quality

---

# Observations

- Reducing feed-forward dimensions reduced model performance and complexity
- Increasing embedding dimensions,attention heads feed forward size and context window resulted in learning and performance improvements of the model
- Further, increasing model depth from 2 to 4 layers enhanced the performance
- Model performance improved with increasing model capacity, indicating baseline model was likely under parameterized
- 4th experiment achieved the best validation loss and lowest perplexity and improved text generation.

# Learning outcomes

- Performing tokenization
- Constucting transformer architecture using PyTorch
- Training models using next token prediction
- Changing parameters have a direct impact on model's learning capabilities

# Conclusion

This lab sheet demonstrates the full workflow of building character level transformer language model. Starting with raw text, model was trained to predict next character in sequence and generate story like texts

- Baseline model learned basic language patterns and achieved validation loss of 1.4099
- Experiment 01 reduced model capacity resulting the performance to degarde and a validation loss of 1.4663
- Experiment 2 increased context length, resulting a validation loss of 1.4598. This indicates a slight improvement in performance
- Experiment 3 achived better results by increasing embedding size, attention heads and feed-forward network dimension
- Finally, experimnet 4 achived the best overall perfomance, with validation loss of 1.0382 and perplexity of 2.8240. This architecture was able to generate more meaningful stories compared to previous experiments
- As a result, experiment 4 was selected as final model and saved.
