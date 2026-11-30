# Labsheet 03 - Developing a Tiny Transformer Language Model

## Objective: Understand how transformer based kanguage models are built & trained from scratch

This pipeline was execute in google colab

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
- No overfitting

Below is the training and validation loss curve
![alt text](screenshots/image-6.png)

---

## Model evaluation

- Evaluated using : validation loss & perplexity

![alt text](screenshots/image-7.png)

- Lower validation loss --> better next token prediction
- 4.10 Perplexity --> model learned meaningful language patterns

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
Epoch 01/20 | train=2.9653 | val=2.5061
Epoch 02/20 | train=2.4577 | val=2.3796
Epoch 03/20 | train=2.3826 | val=2.3252
Epoch 04/20 | train=2.3376 | val=2.2800
Epoch 05/20 | train=2.2863 | val=2.2093
Epoch 06/20 | train=2.2264 | val=2.1440
Epoch 07/20 | train=2.1598 | val=2.0533
Epoch 08/20 | train=2.0864 | val=1.9696
Epoch 09/20 | train=2.0195 | val=1.8972
Epoch 10/20 | train=1.9697 | val=1.8413
Epoch 11/20 | train=1.9275 | val=1.7992
Epoch 12/20 | train=1.8926 | val=1.7671
Epoch 13/20 | train=1.8655 | val=1.7364
Epoch 14/20 | train=1.8363 | val=1.7238
Epoch 15/20 | train=1.8108 | val=1.6703
Epoch 16/20 | train=1.7970 | val=1.6574
Epoch 17/20 | train=1.7724 | val=1.6416
Epoch 18/20 | train=1.7510 | val=1.5987
Epoch 19/20 | train=1.7392 | val=1.5813
Epoch 20/20 | train=1.7173 | val=1.5699

============================================================
Experiment Summary
============================================================
Train Loss:      1.7173
Validation Loss: 1.5699
Perplexity:      4.8059
Parameters:      87,649

Generated Sample:

Once upon a time and the was a stare and with the fell. She little frienday was and and the big the was to the so king and sud the cand it. They she was kice. She par
```

### Experiment 03

![alt text](screenshots/image-10.png)

#### Output:

```text
Epoch 01/20 | train=2.6302 | val=2.3470
Epoch 02/20 | train=2.3071 | val=2.1944
Epoch 03/20 | train=2.1156 | val=1.9372
Epoch 04/20 | train=1.9412 | val=1.7928
Epoch 05/20 | train=1.8287 | val=1.6877
Epoch 06/20 | train=1.7462 | val=1.5913
Epoch 07/20 | train=1.6787 | val=1.5483
Epoch 08/20 | train=1.6278 | val=1.4976
Epoch 09/20 | train=1.5750 | val=1.4400
Epoch 10/20 | train=1.5472 | val=1.4097
Epoch 11/20 | train=1.5193 | val=1.3902
Epoch 12/20 | train=1.4936 | val=1.3531
Epoch 13/20 | train=1.4669 | val=1.3240
Epoch 14/20 | train=1.4481 | val=1.2944
Epoch 15/20 | train=1.4326 | val=1.2908
Epoch 16/20 | train=1.4166 | val=1.2702
Epoch 17/20 | train=1.3912 | val=1.2661
Epoch 18/20 | train=1.3866 | val=1.2454
Epoch 19/20 | train=1.3794 | val=1.2347
Epoch 20/20 | train=1.3556 | val=1.2204

============================================================
Experiment Summary
============================================================
Train Loss:      1.3556
Validation Loss: 1.2204
Perplexity:      3.3887
Parameters:      437,857

Generated Sample:

Once upon a time thought and started to play with his playing enjoyes.

She ran was very so special and saw a big mean too. He help and play with his finds. He said
```

### Experiment 04

![alt text](screenshots/image-11.png)

#### Output:

```text
Epoch 01/20 | train=2.5930 | val=2.3237
Epoch 02/20 | train=2.2708 | val=2.1164
Epoch 03/20 | train=2.0513 | val=1.8585
Epoch 04/20 | train=1.8448 | val=1.6765
Epoch 05/20 | train=1.7121 | val=1.5440
Epoch 06/20 | train=1.6192 | val=1.4587
Epoch 07/20 | train=1.5446 | val=1.4034
Epoch 08/20 | train=1.4940 | val=1.3352
Epoch 09/20 | train=1.4544 | val=1.3016
Epoch 10/20 | train=1.4175 | val=1.2704
Epoch 11/20 | train=1.3912 | val=1.2613
Epoch 12/20 | train=1.3666 | val=1.2169
Epoch 13/20 | train=1.3360 | val=1.2053
Epoch 14/20 | train=1.3216 | val=1.1893
Epoch 15/20 | train=1.3116 | val=1.1747
Epoch 16/20 | train=1.2891 | val=1.1718
Epoch 17/20 | train=1.2728 | val=1.1460
Epoch 18/20 | train=1.2604 | val=1.1358
Epoch 19/20 | train=1.2547 | val=1.1243
Epoch 20/20 | train=1.2464 | val=1.1207

============================================================
Experiment Summary
============================================================
Train Loss:      1.2464
Validation Loss: 1.1207
Perplexity:      3.0669
Parameters:      834,401

Generated Sample:

Once upon a time there was a big great and grandpa around parents. She thought it was a rabbit and said, "I pick you can play out the colorful of the garden. It was a
```

## Comaprison

| Model        | Validation Loss | Perplexity |
| ------------ | --------------- | ---------- |
| Baseline     | 1.4099          | 4.0954     |
| Experiment 1 | 1.4663          | 4.3333     |
| Experiment 2 | 1.5699          | 4.8059     |
| Experiment 3 | 1.2204          | 3.3887     |
| Experiment 4 | 1.1207          | 3.0669     |

- Increased model capacity lead to performance and generated text improvement.
- Best performing model is from experiment 4

## Saving best model

Best performing model (experiment 4) was saved in a checkpoint allowing to be reloaded.
![alt text](screenshots/image-12.png)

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

- Increasing model size improved learning
- Perplexity reduced as model complexity increased
- Generated stories got more coherant in larger models although not fully accurate

# Learning outcomes

- Performing tokenization
- Constucting transformer architecture using PyTorch
- Training models using next token prediction
