# Labsheet 01 - Sentiment Analysis Using Traditional Machine Learning

## Objective: Study NLP techniques using sentiment analysis

## What the pipeline include:

- Dataset loading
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
![alt text](screenshots/image-3.png)

- Highest F1 score - Log regression with TF-IDF
- It is besdt performing from all models.

## Model testing

- Tested using few examples I gave
  ![alt text](screenshots/image-4.png)
  ![alt text](screenshots/image-5.png)

- Model predicted unseen examples successfully

## Observations

- TF-IDF generated better results than BoW
- Logistic regression with TF-IDF achived best balance between precision and recall
- Log regression with TF-IDF performed well with the tested examples

## Learning outcomes

- Converting text to vector representations
- Sentiment analysis training
