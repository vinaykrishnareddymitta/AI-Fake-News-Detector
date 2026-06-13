import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.naive_bayes import MultinomialNB

from sklearn.pipeline import Pipeline

import joblib



data=pd.read_csv(
"dataset.csv"
)



X=data["text"]

y=data["label"]



model=Pipeline(

[

("tfidf",TfidfVectorizer()),

("classifier",MultinomialNB())

]

)



model.fit(
X,
y
)



joblib.dump(
model,
"model.pkl"
)



print(
"Fake News Model Created"
)