import google.generativeai as genai



genai.configure(
api_key="YOUR_API_KEY"
)



model=genai.GenerativeModel(
"gemini-pro"
)




def explain(text,result):


    prompt=f"""

Analyze this news.


News:

{text}


Prediction:

{result}


Explain possible reasons.

Mention:

- credibility
- suspicious claims
- language patterns


"""


    response=model.generate_content(
        prompt
    )


    return response.text