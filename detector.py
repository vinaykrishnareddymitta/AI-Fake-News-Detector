import joblib



model=joblib.load(
"model.pkl"
)



def predict_news(text):


    prediction=model.predict(
        [text]
    )[0]



    probability=model.predict_proba(
        [text]
    ).max()



    score=round(
        probability*100,
        2
    )



    return {

    "Result":prediction,

    "Authenticity Score":score

    }