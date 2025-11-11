# week3_chatbot.py
# week 3 - smart ev chatbot assistant
# by sritesh :)

import joblib
import numpy as np
import pandas as pd
import random

print("hey there 👋 i'm your ev assistant bot :)")
print("i can chat with you and also predict electric vehicle range ⚡")
print("just talk to me naturally! (type 'exit' to stop)\n")

# try loading files
try:
    model = joblib.load("best_ev_model.pkl")
except:
    model = None

try:
    df = pd.read_csv("electric_vehicle_data.csv")
except:
    df = None

# some small talk replies
greetings = ["hey!", "hi there!", "hello 👋", "yo!", "hey hey :)"]
reactions = ["that's cool!", "nice 😄", "interesting!", "haha got it 😅", "i like that!"]
help_text = [
    "btw i can also help with ev stuff like predicting range or showing model info 🚗",
    "if you want, i can tell about models or predict range!",
    "wanna see dataset details or predict ev range?",
    "you can type 'predict', 'model info', or 'data info' anytime 👍",
]

while True:
    user = input("you: ").lower().strip()

    if user in ["exit", "bye", "quit"]:
        print("bot: bye 👋 see you soon!")
        break

    # greetings
    elif any(word in user for word in ["hi", "hello", "hey"]):
        print("bot:", random.choice(greetings), "how's it going?")
        print("bot:", random.choice(help_text))

    # positive reactions
    elif any(word in user for word in ["cool", "nice", "great", "awesome", "good", "fine", "super", "wow"]):
        print("bot:", random.choice(reactions))
        print("bot:", random.choice(help_text))

    # ask about models
    elif "model" in user and ("info" in user or "best" in user):
        print("bot: we tried 3 models: Linear Regression, Decision Tree, and Random Forest 🌲")
        print("bot: Random Forest worked best with accuracy around 0.93 🎯")
        print("bot: want to predict range using it? type 'predict'")

    # performance
    elif "performance" in user:
        print("bot: model performance is saved in 'model_performance.png' 📊")
        print("bot: Random Forest shows best results overall ⚡")

    # dataset info
    elif "data" in user or "dataset" in user:
        if df is not None:
            print(f"bot: dataset has {df.shape[0]} rows and {df.shape[1]} columns.")
            print(f"bot: sample columns: {', '.join(df.columns[:5])}")
            print("bot: it includes specs like battery, range, efficiency, etc.")
        else:
            print("bot: dataset not found 😢 put 'electric_vehicle_data.csv' in same folder!")

    # prediction
    elif "predict" in user or "range" in user:
        if model is None:
            print("bot: model not found! make sure 'best_ev_model.pkl' is in this folder ⚠️")
            continue
        print("bot: okay let's predict the ev range 🚗")
        try:
            b = float(input("enter battery capacity (kWh): "))
            s = float(input("enter top speed (km/h): "))
            e = float(input("enter efficiency (Wh/km): "))
            X = np.array([[b, s, e]])
            y_pred = model.predict(X)
            print(f"bot: estimated range is around {round(y_pred[0], 2)} km ⚡")
            print("bot: want to try again or ask something else?")
        except:
            print("bot: oops! please enter only numbers 😅")

    # general questions
    elif "how" in user:
        print("bot: i'm doing great 😄 just helping you with ev stuff!")
        print("bot: what about you? want to know about model or predict range?")

    elif "help" in user:
        print("bot: sure! i can help with:")
        print("1️⃣ ev range prediction")
        print("2️⃣ model info")
        print("3️⃣ dataset details")
        print("type any of these to start 🚀")

    else:
        # fallback for unknown messages
        print("bot:", random.choice(reactions))
        print("bot:", random.choice(help_text))
