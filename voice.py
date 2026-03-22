import os
import time
import datetime
import webbrowser
import wikipedia
import pyjokes
import wolframalpha
import speech_recognition as sr
import pyttsx3

# Initialize text‑to‑speech engine (macOS)
engine = pyttsx3.init('nsss')  # 'nsss' is the macOS engine

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning!")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am your virtual assistant. How can I help you?")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print("User said:", query)
        return query.lower()
    except Exception as e:
        print("Could not understand audio.")
        return ""

# Clear terminal (macOS)
clear = lambda: os.system('clear')

if __name__ == '__main__':
    clear()
    wishMe()

    while True:
        query = takeCommand()

        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=3)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except Exception as e:
                speak("Sorry, I couldn't find that on Wikipedia.")

        elif 'open youtube' in query:
            speak("Here you go to YouTube")
            webbrowser.open("https://www.youtube.com")

        elif 'open google' in query:
            speak("Here you go to Google")
            webbrowser.open("https://www.google.com")

        elif 'open stackoverflow' in query:
            speak("Here you go to Stack Overflow. Happy coding!")
            webbrowser.open("https://stackoverflow.com")

        elif 'play music' in query or 'play song' in query:
            speak("Here you go with music")
            # music_dir = "G:\\Song"
            # music_dir = "C:\\Users\\GAURAV\\Music"  # Windows path
            # songs = os.listdir(music_dir)
            # print(songs)
            # os.startfile(os.path.join(music_dir, songs[1]))
            speak("Music playback is disabled on this system.")

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")

        elif 'open opera' in query:
            # codePath = r"C:\\Users\\GAURAV\\AppData\\Local\\Programs\\Opera\\launcher.exe"
            # os.startfile(codePath)
            speak("Opening Opera is disabled on this system.")

        elif 'email to gaurav' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "receiver@example.com"  # Replace with real email
                # sendEmail(to, content)
                speak("Email has been sent!")
            except Exception as e:
                print(e)
                speak("I am not able to send this email")

        elif 'send a mail' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                speak("Whom should I send?")
                to = input()
                # sendEmail(to, content)
                speak("Email has been sent!")
            except Exception as e:
                print(e)
                speak("I am not able to send this email")

        elif 'how are you' in query:
            speak("I am fine, thank you")
            speak("How are you, Sir?")

        elif 'fine' in query or 'good' in query:
            speak("It's good to know that you are fine")

        elif 'change my name to' in query:
            query = query.replace("change my name to", "")
            assname = query.strip()

        elif 'change name' in query:
            speak("What would you like to call me, Sir?")
            assname = takeCommand()
            speak("Thanks for naming me")

        elif "what's your name" in query or "what is your name" in query:
            speak("My friends call me")
            speak(assname)
            print("My friends call me", assname)

        elif 'exit' in query:
            speak("Thanks for giving me your time")
            break  # use break instead of exit() for cleaner loop

        elif 'who made you' in query or 'who created you' in query:
            speak("I have been created by Gaurav.")

        elif 'joke' in query:
            joke = pyjokes.get_joke()
            speak(joke)

        elif 'calculate' in query:
            try:
                app_id = "YOUR_WOLFRAMALPHA_API_ID"  # Replace with real ID
                client = wolframalpha.Client(app_id)
                indx = query.lower().split().index('calculate')
                query = query.split()[indx + 1:]
                res = client.query(' '.join(query))
                answer = next(res.results).text
                print("The answer is " + answer)
                speak("The answer is " + answer)
            except Exception as e:
                speak("Sorry, I couldn't calculate that.")

        elif 'search' in query or 'play' in query:
            query = query.replace("search", "")
            query = query.replace("play", "")
            query = query.strip()
            if query:
                speak(f"Searching for {query}")
                webbrowser.open(f"https://www.google.com/search?q={query}")

        elif 'who i am' in query:
            speak("If you talk then definitely you are human.")

        elif 'why you came to world' in query:
            speak("Thanks to Gaurav. Further, it's a secret.")

        elif 'power point presentation' in query:
            # power = r"C:\\Users\\GAURAV\\Desktop\\Minor Project\\Presentation\\Voice Assistant.pptx"
            # os.startfile(power)
            speak("Opening PowerPoint presentation is disabled on this system.")

        elif 'is love' in query:
            speak("It is the 7th sense that destroys all other senses.")

        elif 'who are you' in query:
            speak("I am your virtual assistant created by Gaurav.")

        elif 'reason for you' in query:
            speak("I was created as a minor project by Mister Gaurav.")

        elif 'change background' in query:
            # ctypes.windll.user32.SystemParametersInfoW(20, 0, "Location of wallpaper", 0)
            speak("Changing background is disabled on this system.")

        elif 'open bluestack' in query:
            # appli = r"C:\\ProgramData\\BlueStacks\\Client\\Bluestacks.exe"
            # os.startfile(appli)
            speak("Opening BlueStacks is disabled on this system.")

        elif 'news' in query:
            try:
                # jsonObj = urlopen('''https://newsapi.org/v1/articles?source=the-times-of-india&sortBy=top&apiKey=YOUR_API_KEY''')
                # data = json.load(jsonObj)
                # i = 1
                # speak('Here are some top news from The Times of India')
                # print('=============== TIMES OF INDIA ============' + '\n')
                # for item in data['articles']:
                #     print(str(i) + '. ' + item['title'] + '\n')
                #     print(item['description'] + '\n')
                #     speak(str(i) + '. ' + item['title'] + '\n')
                #     i += 1
                speak("News feature is disabled on this system.")
            except Exception as e:
                print(str(e))

        elif 'lock window' in query:
            # ctypes.windll.user32.LockWorkStation()
            speak("Locking the device is disabled on this system.")

        elif 'shutdown system' in query:
            # subprocess.call('shutdown /p /f')
            speak("Shutting down the system is disabled on this system.")

        elif 'empty recycle bin' in query:
            # winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=True)
            speak("Emptying recycle bin is disabled on this system.")

        elif "don't listen" in query or "stop listening" in query:
            speak("For how much time do you want to stop listening?")
            try:
                a = int(takeCommand())
                time.sleep(a)
                print(f"Paused for {a} seconds.")
            except ValueError:
                speak("Sorry, I didn't understand the time.")

        elif "where is" in query:
            query = query.replace("where is", "")
            location = query.strip()
            if location:
                speak("User asked to locate")
                speak(location)
                webbrowser.open("https://www.google.com/maps/place/" + location)
            else:
                speak("Please specify a location.")

        elif "camera" in query or "take a photo" in query:
            # ec.capture(0, "Jarvis Camera ", "img.jpg")
            speak("Taking a photo is disabled on this system.")

        elif "restart" in query:
            # subprocess.call(["shutdown", "/r"])
            speak("Restarting the system is disabled on this system.")

        elif "hibernate" in query or "sleep" in query:
            # subprocess.call("shutdown /h")
            speak("Hibernating is disabled on this system.")

        elif "log off" in query or "sign out" in query:
            # subprocess.call(["shutdown", "/l"])
            speak("Logging off is disabled on this system.")

        elif "write a note" in query:
            speak("What should I write, Sir?")
            note = takeCommand()
            file = open('jarvis.txt', 'w')
            speak("Sir, should I include date and time?")
            snfm = takeCommand()
            if 'yes' in snfm or 'sure' in snfm:
                strTime = datetime.datetime.now().strftime("%H:%M:%S")
                file.write(strTime)
                file.write(" :- ")
                file.write(note)
            else:
                file.write(note)
            file.close()

        elif "show note" in query:
            speak("Showing notes")
            try:
                file = open("jarvis.txt", "r")
                content = file.read()
                print(content)
                speak(content[:200])  # Speak first 200 chars
                file.close()
            except FileNotFoundError:
                speak("No notes found.")

        elif "update assistant" in query:
            speak("After downloading the file, please replace this file with the downloaded one.")
            # url = '# url after uploading file'
            # r = requests.get(url, stream=True)
            # with open("Voice.py", "wb") as Pypdf:
            #     total_length = int(r.headers.get('content-length'))
            #     for ch in progress.bar(r.iter_content(chunk_size=2391975),
            #                           expected_size=(total_length / 1024) + 1):
            #         if ch:
            #             Pypdf.write(ch)
            speak("Update assistant feature is disabled on this system.")

        elif "jarvis" in query:
            wishMe()
            speak("Jarvis 1 point 0 in your service, Mister")
            speak(assname)

        elif "weather" in query:
            try:
                api_key = "YOUR_OPENWEATHER_API_KEY"  # Replace with real key
                base_url = "http://api.openweathermap.org/data/2.5/weather?"
                speak("City name")
                print("City name: ")
                city_name = takeCommand()
                if city_name:
                    complete_url = base_url + "appid=" + api_key + "&q=" + city_name
                    response = requests.get(complete_url)
                    x = response.json()
                    if x["cod"] != "404":
                        y = x["main"]
                        current_temperature = y["temp"]
                        current_pressure = y["pressure"]
                        current_humidity = y["humidity"]
                        z = x["weather"]
                        weather_description = z[0]["description"]
                        msg = (f"Temperature (in Kelvin) = {current_temperature}\n"
                               f"Atmospheric pressure (in hPa) = {current_pressure}\n"
                               f"Humidity (in percentage) = {current_humidity}\n"
                               f"Description = {weather_description}")
                        print(msg)
                        speak("The weather is " + weather_description)
                    else:
                        speak("City not found.")
                else:
                    speak("Please say a city name.")
            except Exception as e:
                speak("Sorry, I couldn't get the weather.")

        elif "send message" in query:
            # account_sid = 'Account Sid key'
            # auth_token = 'Auth token'
            # client = Client(account_sid, auth_token)
            # message = client.messages.create(
            #     body=takeCommand(),
            #     from_='Sender No',
            #     to='Receiver No'
            # )
            # print(message.sid)
            speak("Send message feature is disabled on this system.")

        elif "good morning" in query:
            speak("A warm " + query)
            speak("How are you, Mister?")
            speak(assname)

        elif "will you be my gf" in query or "will you be my bf" in query:
            speak("I'm not sure about that; maybe you should give me some time.")

        elif "how are you" in query:
            speak("I'm fine, glad you asked that.")

        elif "i love you" in query:
            speak("It's hard to understand.")

        elif "what is" in query or "who is" in query:
            try:
                client = wolframalpha.Client("YOUR_WOLFRAMALPHA_API_ID")  # Replace with real ID
                res = client.query(query)
                answer = next(res.results).text
                print("Answer:", answer)
                speak(answer)
            except StopIteration:
                speak("No results found.")
            except Exception as e:
                speak("Sorry, I couldn't get an answer.")
