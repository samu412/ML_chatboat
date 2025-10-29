# from chatbot import chatbot
# from flask import Flask, render_template, request

# app = Flask(__name__)
# app.static_folder = 'static'

# @app.route("/")
# def home():
#     return render_template("index.html")

# @app.route("/get")
# def get_bot_response():
#     userText = request.args.get('msg')
#     return str(chatbot.get_response(userText))

# if __name__ == "__main__":
#     app.run() 



from chatbot import chatbot  # ✅ Importing trained chatbot
from flask import Flask, render_template, request

app = Flask(__name__)
app.static_folder = 'static'

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get")
def get_bot_response():
    userText = request.args.get('msg')
    response = chatbot.get_response(userText)
    print(f"🗣️ User: {userText} | 🤖 Chatbot: {response}")  #  Debugging is happening here
    return str(response)

if __name__ == "__main__":
    app.run(debug=True)  
