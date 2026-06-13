from fastapi import FastAPI


from detector import predict_news


from agents.reason_agent import explain



app=FastAPI()



@app.get("/")

def home():


    return {

    "message":

    "AI Fake News Detector Running"

    }





@app.post("/detect")


def detect(
news:str
):


    prediction=predict_news(
        news
    )



    reason=explain(
        news,
        prediction
    )



    return {

    "Prediction":

    prediction,


    "AI Reason":

    reason

    }