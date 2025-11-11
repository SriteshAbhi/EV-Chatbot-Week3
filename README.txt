# EV Chatbot Assistant – Week 3 🤖

### ✨ Overview
In this week, I created a chatbot that can talk naturally like a human and help users with **Electric Vehicle (EV)** information.  
It can also use the trained **Random Forest ML model** to predict the EV range based on user input.

---

### 🧠 What It Does
- Talks like a real assistant (friendly and natural)
- Predicts **EV range** using the trained ML model (`best_ev_model.pkl`)
- Shares info about models used (Linear, Decision Tree, Random Forest)
- Shows dataset info like number of rows and sample columns
- Explains model performance (from `model_performance.png`)
- Handles random user replies like “okay”, “cool”, “wow”, etc.

---

### 📂 Files in the Folder
| File | Description |
|------|--------------|
| `week3_chatbot.py` | Main chatbot code |
| `best_ev_model.pkl` | Saved ML model from Week-2 |
| `electric_vehicle_data.csv` | Dataset used for prediction |
| `model_performance.png` | Model comparison image |
| `README.md` | This file |

---

### ⚙️ How to Run
1. Keep all files in the same folder  
2. Open terminal or VS Code  
3. Run the command:
   ```bash
   python week3_chatbot.py
   ```
4. Chat naturally!  
   Example:
   ```
   hi
   model info
   predict
   data info
   bye
   ```

---

### 🧩 Example Output
```
hey there 👋 i'm your ev assistant bot :)
i can chat with you and also predict electric vehicle range ⚡
type 'show options' or 'predict' to start

you: hi
bot: hey! how’s it going? btw i can also help with ev stuff like predicting range 🚗
you: predict
bot: okay let’s predict the ev range 🚗
enter battery capacity (kWh): 60
enter top speed (km/h): 180
enter efficiency (Wh/km): 150
bot: estimated range is around 485.76 km ⚡
```

---

### 💬 My Learning
This week I learned:
- How to combine **Machine Learning models** with **chatbot logic**
- How to make user-interactive programs in Python
- How to load models and use them for predictions
- How to handle user inputs and natural responses

---

### 🧠 Best Model Used
**Random Forest Regressor** (Accuracy ~0.93)

---

### 👨‍💻 Author
**Sritesh Ramagiriwar**  
AI-ML Virtual Internship | Edunet Foundation  
