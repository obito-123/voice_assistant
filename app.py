from flask import Flask, render_template, request, jsonify
import os
import time
import datetime
import webbrowser
import wikipedia
import pyjokes
import wolframalpha
import speech_recognition as sr
import pyttsx3

app = Flask(__name__, template_folder='templates', static_folder='static')

# Initialize text‑to‑speech (macOS)
engine = pyttsx3.init('nsss')

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        return "Good morning!"
    elif hour < 18:
        return "Good afternoon!"
    else:
        return "Good evening!"

def assistant_reply(query):
    query = query.lower().strip()

    if 'time' in query:
        strTime = datetime.datetime.now().strftime("%H:%M:%S")
        return f"The time is {strTime}"

    elif 'date' in query:
        today = datetime.datetime.now().strftime("%d %B %Y")
        return f"Today is {today}"

    elif 'wikipedia' in query:
        query = query.replace("wikipedia", "").strip()
        if query:
            try:
                results = wikipedia.summary(query, sentences=2)
                return results[:200] + "..."
            except Exception:
                return "Sorry, I couldn't find that on Wikipedia."
        else:
            return "Please say what you want to search."

    elif 'open youtube' in query:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."

    elif 'open google' in query:
        webbrowser.open("https://www.google.com")
        return "Opening Google."

    elif 'search' in query or 'play' in query:
        query = query.replace("search", "").replace("play", "").strip()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
            return f"Searching for {query}."
        else:
            return "What should I search for?"

    elif 'joke' in query:
        return pyjokes.get_joke()

    elif 'weather' in query:
        return "Weather feature is not fully implemented yet."

    elif 'what is' in query or 'who is' in query:
        try:
            client = wolframalpha.Client("YOUR_WOLFRAMALPHA_API_ID")
            res = client.query(query)
            answer = next(res.results).text
            return answer
        except Exception:
            return "Sorry, I couldn't get an answer."

    else:
        return "I didn't understand that. Try asking about time, date, search, or a joke."

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    query = data.get('query', '')
    reply = assistant_reply(query)
    return jsonify({'reply': reply})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
