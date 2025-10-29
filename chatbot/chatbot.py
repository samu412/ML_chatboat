# from chatterbot import ChatBot
# from chatterbot.trainers import ListTrainer
# from chatterbot.trainers import ChatterBotCorpusTrainer
# import os

# # Creating ChatBot Instance
# chatbot = ChatBot(
#     'travelaBot',
#     storage_adapter='chatterbot.storage.SQLStorageAdapter',
#     logic_adapters=[
#         'chatterbot.logic.MathematicalEvaluation',
#         'chatterbot.logic.TimeLogicAdapter',
#         'chatterbot.logic.BestMatch',
#         {
#             'import_path': 'chatterbot.logic.BestMatch',
#             'default_response': 'I am sorry, but I do not understand. I am still learning.',
#             'maximum_similarity_threshold': 0.30
#         }
#     ],
#     database_uri='sqlite:///database.sqlite3'
# )

# # Correct file paths
# ques_ans_path = r"D:\chatbot\chatbot\training_data\ques_ans.txt"
# personal_ques_path = r"D:\chatbot\chatbot\training_data\personal_ques.txt"

# # Read training data safely
# def read_training_file(file_path):
#     try:
#         with open(file_path, "r", encoding="utf-8") as file:
#             return file.read().splitlines()
#     except FileNotFoundError:
#         print(f"Error: {file_path} not found.")
#         return []

# training_data_quesans = read_training_file(ques_ans_path)
# training_data_personal = read_training_file(personal_ques_path)

# # Ensure even number of lines (each question must have an answer)
# if len(training_data_quesans) % 2 != 0:
#     print("Warning: training_data_quesans has an uneven number of lines.")
# if len(training_data_personal) % 2 != 0:
#     print("Warning: training_data_personal has an uneven number of lines.")

# # Structure training data as question-answer pairs
# formatted_training_data = []
# for i in range(0, len(training_data_quesans) - 1, 2):
#     formatted_training_data.append((training_data_quesans[i], training_data_quesans[i + 1]))

# for i in range(0, len(training_data_personal) - 1, 2):
#     formatted_training_data.append((training_data_personal[i], training_data_personal[i + 1]))

# # Train Chatbot
# trainer = ListTrainer(chatbot)
# for question, answer in formatted_training_data:
#     trainer.train([question, answer])

# trainer_corpus=  ChatterBotCorpusTrainer(chatbot)
# trainer_corpus.train(
#     'chatterbot.corpus.english'
# )

# # Test Chatbot
# response = chatbot.get_response("Which Unesco world heritage sites are in Maharashtra?")
# print(response)







































from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer, ChatterBotCorpusTrainer
import os

# ✅ Creating ChatBot Instance
chatbot = ChatBot(
    'travelaBot',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    logic_adapters=[
        'chatterbot.logic.MathematicalEvaluation',
        'chatterbot.logic.TimeLogicAdapter',
        'chatterbot.logic.BestMatch',
        {
            'import_path': 'chatterbot.logic.BestMatch',
            'default_response': 'I am sorry, but I do not understand. I am still learning.',
            'maximum_similarity_threshold': 0.30
        }
    ],
    database_uri='sqlite:///database.sqlite3'  # Ensuring the database is created
)

# ✅ Fixing File Paths (Using Absolute Paths)
ques_ans_path = r"D:\chatbot\chatbot\training_data\ques_ans.txt"
personal_ques_path = r"D:\chatbot\chatbot\training_data\personal_ques.txt"

# ✅ Check if Files Exist
if not os.path.exists(ques_ans_path):
    print(f"❌ ERROR: File NOT found: {ques_ans_path}")
else:
    print(f"✅ File found: {ques_ans_path}")

if not os.path.exists(personal_ques_path):
    print(f"❌ ERROR: File NOT found: {personal_ques_path}")
else:
    print(f"✅ File found: {personal_ques_path}")

# ✅ Read Training Data Safely
def read_training_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = file.read().splitlines()
            if len(data) == 0:
                print(f"⚠️ WARNING: {file_path} is empty.")
            return data
    except Exception as e:
        print(f"❌ ERROR: Could not read {file_path}: {e}")
        return []

training_data_quesans = read_training_file(ques_ans_path)
training_data_personal = read_training_file(personal_ques_path)

# ✅ Ensure Even Number of Lines (Each Question Must Have an Answer)
if len(training_data_quesans) % 2 != 0:
    print("⚠️ WARNING: training_data_quesans has an uneven number of lines.")
if len(training_data_personal) % 2 != 0:
    print("⚠️ WARNING: training_data_personal has an uneven number of lines.")

# ✅ Structure Training Data as Question-Answer Pairs
formatted_training_data = []
for i in range(0, len(training_data_quesans) - 1, 2):
    formatted_training_data.append((training_data_quesans[i], training_data_quesans[i + 1]))

for i in range(0, len(training_data_personal) - 1, 2):
    formatted_training_data.append((training_data_personal[i], training_data_personal[i + 1]))


trainer = ListTrainer(chatbot)
for question, answer in formatted_training_data:
    trainer.train([question, answer])


trainer_corpus = ChatterBotCorpusTrainer(chatbot)
trainer_corpus.train("chatterbot.corpus.english")

# ✅ Test Chatbot
response = chatbot.get_response("What is your name?")
print(f"🤖 Chatbot Response: {response}")
