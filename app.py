import requests
from flask import Flask, request, jsonify
app=Flask(__name__)

endpoint = "https://pal-language.cognitiveservices.azure.com/language/:query-knowledgebases?projectName=pal-qna-knowledgebase&api-version=2021-10-01&deploymentName=production"
apiKey = "41oP0wDETRGM8w0Wm72tXd5YgB4TBpdrpenbLIbohG80XqgSziKqJQQJ99BIACYeBjFXJ3w3AAAaACOGC3BC"
headers = {
    "Ocp-Apim-Subscription-Key": apiKey,
    "Content-Type" : "application/json"
}

@app.route("/")
def home():
    return "home"

@app.route("/askQuestion", methods=['POST'])
def askQuestion():
    question = request.json.get("question")
    data={
        "question": question,
        "top": 1 #only return the top most answer
    }
    response = requests.post(endpoint, headers=headers, json=data)
    result = response.json()
    return jsonify( { "answer" : result["answers"][0] })

if __name__ == "__main__":
    app.run(debug=True)

# print(" Pal Support Bot (type 'exit' to quit)")
# while True:
#     userInput = input("You: ")
#     if(userInput.lower() in ["exit", "quit"]):
#         print("Bot: Goodbye! ")
#         break
#     answer = askQuestion(userInput)
#     print(f"Bot: {answer}")

