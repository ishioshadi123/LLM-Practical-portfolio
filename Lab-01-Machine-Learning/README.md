# Labsheet 01 - Sentiment Analysis Using Traditional Machine Learning

# NLP_semantic_sess01.ipynb

## Objective: Study NLP techniques using sentiment analysis

```text
This pipeline is executed in VS code

```

## What the pipeline include:

- Dataset loading (IMDB Labelled sentences)
  (rename col names, check missing, remove duplicates)
- Text Preprocessing
  (lowercase the text, remove punctustion, extra characters, extra spaces)
- Basic exploration
  (positive and negative examples, common words)
- Data split (startified sampling - 80%/20%)
- BoW and TF-IDF feature extracting
- Model train
- Evaluation
- Predicting

## Duplicate handling

- Three duplicted detected - removed
  ![alt text](screenshots/image-6.png)

## Explore texts

- Most common words:
  movie, film, 0, 1, one, bad, all, good ,like..

- Most common positive words:
  movie , film, 0, good , one

- Most common negative words:
  1 , movie, 0, film, bad

  ![alt text](screenshots/image-7.png)

## BoW feature extraction

- Bag of Word feature extraction was implemented using COuntVectorizer()
  ![alt text](screenshots/image.png)

## Model training

- 2 main ML algortithms were trained - BoW and TF-IDF
- All together 4 seperate models were trained
  ![alt text](screenshots/image-1.png)
- TF-IDF was included additionally to add higher importance to informative words and reduce impact of common ones

## Model evaluation

Evaluated using:

- accuracy, precision, recall, F1 score
- Confusion matrix

![alt text](screenshots/image-2.png)

- Highest F1 score of 76.92% is achived by Log regression with TF-IDF
- It is best performing from all models.

<br>

![alt text](screenshots/image-3.png)

## Model testing

- Tested using few examples I gave
  ![alt text](screenshots/image-4.png)
  ![alt text](screenshots/image-5.png)

- Model predicted unseen examples successfully

## Observations

- Overall, TF-IDF generated better results than BoW
- Logistic regression with TF-IDF achived best balance between precision and recall
- Log regression with TF-IDF performed well with unseen test examples

## Learning outcomes

- Converting text to vector representations
- Sentiment analysis training and evaluation
- Comparison of different feature extraction mechanisms
- Identified best model from evaluation metrics

<br>

---

<br>
<br>
<br>
<br>
<br>

# Sentiment Analysis using Embedding + LSTM

# LSTM_Embedding_sess02.ipynb

- A sentiment analysis using DL techniques for sentiment classificaation.
- Long short term memory (LSTM) and embedding layer used to learn patterns

## Pipeline:

- Load ans inspect dataset (IMDB Labelled sentences)
- Clean & preprocess text
- Analyze word frequency
- Dataset splitting and tokenize text
- Apply sequence padding
- Building Embedding + LSTM
  <br>

![alt text](screenshots/sess2-1.png)

- Train using EarlyStopping and evaluate performance
  <br>

![alt text](screenshots/sess2-2.png)
<br>

![alt text](screenshots/sess2-3.png)

- Test predictions on new sentences

## Results

- Model was bale to accurately predict the sentiments
  <br>

![alt text](screenshots/sess2-4.png)
