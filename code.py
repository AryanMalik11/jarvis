from email.mime import audio 
from platform import release 
from time import strftime 
from winreg import QueryValue 
from winsound import PlaySound 
import pyttsx3 
import speech_recognition as nk 
import webbrowser 
import os 
import wikipedia 
import datetime 
import sys 
import smtplib 
import random 
import pywhatkit 
import pyaudio 
import sendwhappmsg 
import pyautogui 
import keyboard 
from googletrans import Translator 
import openai 
from key import apikey 
 
# import pyjokes 
# from PyDictionary import PyDictionary as Diction++++   # --> not installed. 
chatHis = "" 
 
 
jarvis = pyttsx3.init('sapi5') 
voices = jarvis.getProperty('voices') 
print(voices) 
jarvis.setProperty('voice', voices[0].id) 
jarvis.setProperty('rate', 175) 
 
 
def speak(audio): 
    print('  ') 
    jarvis.say(audio) 
    print(audio) 
    print(" ") 
    jarvis.runAndWait() 
def takecommand(): 
    command = nk.Recognizer() 
    with nk.Microphone() as source: 
        print("Listening...") 
        command.pause_threshold = 1 
        audio = command.listen(source) 
 
        try: 
            print("Recognizing...") 
            query = command.recognize_google(audio, language='en-in') 
            print(f"You said:{query}") 
 
        except Exception as e: 
            print(e) 
            print("Say that again.") 
            speak("say that again, sir") 
            return "None" 
 
        return query 
 
def wishMe(): 
    hour = int(datetime.datetime.now().hour) 
    if hour>=0 and hour<12: 
                speak("Good morning , sir") 
                speak("I am jarvis, Your personal assistant.")   
                strTime = datetime.datetime.now().strftime("%H:%M:%S") 
                # print(strTime)   
                speak(f"current time is {strTime}")           
                speak("Please tell me how may I help you..,sir") 
 
    elif hour>=12 and hour<18: 
        speak("Good Afternoon!,sir")  
        speak("I am jarvis, Your personal assistant.")   
        strTime = datetime.datetime.now().strftime("%H:%M:%S") 
        # print(strTime)   
        speak(f"current time is {strTime}")           
        speak("Please tell me how may I help you..")   
  
    else: 
        speak("Good Evening!,sir")    
        speak("I am jarvis, Your personal assistant.")   
        strTime = datetime.datetime.now().strftime("%H:%M:%S") 
        # print(strTime)   
        speak(f"current time is {strTime}")           
        speak("Please tell me how may I help you..")  
 
def music(): 
    speak("Tell me the name of the song..") 
 
    pywhatkit.playonyt(takecommand()) 
    speak("Your song has been started, enjoy sir") 
 
 
 
def whatsapp(): 
    # speak("tell me the name of the person") 
    # name=takecommand() 
    # if 'story' in name: 
    #  speak("tell me the message:") 
    # msg=takecommand() 
    # speak("tell me the time, sir:") 
    # speak("time in hours") 
    # hour=int(takecommand()) 
    # speak("Time in minutes:") 
    # min=int(takecommand()) 
    sendwhappmsg.sendmsgto("+917895970549", "hello budddy.") 
    speak("ok sir, sending message to this number! ") 
    ''' 
    else: 
        speak("Tell me the whatsapp number :") 
        phone=int(takecommand())     
        ph='+91'+phone 
        speak("tell me the message:") 
        msg=takecommand() 
        speak("tell me the time, sir:") 
        speak("time in hours") 
        hour=int(takecommand()) 
        speak("Time in minutes:") 
        min=int(takecommand()) 
        pywhatkit.sendwhatmsg(ph,msg,hour,min,wait_time=20) 
        speak("ok sir, sending message to this number! ")  
        ''' 
 
 
def openApplication(): 
 
 
 
    # speak("teLl me the name of the application which you want to open, sir") 
    # query=takecommand().lower() 
    # speak("ok sir, wait a second!") 
 
    # if 'chrome' in query: 
    #     os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe") 
    pass 
 
 
def autoYt(): 
    speak("taking control  ,sir") 
    speak("whats your command sir..") 
    while(True): 
        comm = takecommand().lower() 
        if 'stop' in comm: 
            keyboard.press("k") 
        if 'start' in comm: 
            keyboard.press("k") 
        elif 'full screen' in comm: 
            keyboard.press("f") 
        elif 'small screen' in comm: 
            keyboard.press("t") 
        elif 'minimise' in comm: 
            keyboard.press("i") 
        elif 'mute' in comm: 
            keyboard.press("m") 
        elif 'skip' in comm: 
            keyboard.press("l") 
        elif 'back' in comm: 
            keyboard.press("j") 
 
 
        elif 'control back' in comm: 
            break 
 
 
def TakeHindi(): 
    command = nk.Recognizer() 
    with nk.Microphone() as source: 
        print("Listening....") 
        command.pause_threshold = 1 
        audio = command.listen(source) 
 
        try: 
            print("Recognizing....") 
            query = command.recognize_google(audio, language='hi') 
            print(f"You Said : {query}") 
 
        except: 
            # print("Nahi chalega saala!") 
            return "none" 
 
        return query.lower() 
 
 
def Tran(): 
    speak("Tell me the line!") 
    line = TakeHindi() 
    traslate = Translator() 
    result = traslate.translate(line) 
    texT = result.text 
    speak(texT) 
    print(texT) 
 
 
 
def autoChrome(): 
    speak("Taking control sir..") 
    speak("whats your command, sir") 
    while(True): 
        comm = takecommand().lower() 
        if 'new window' in comm: 
            keyboard.press_and_release('ctrl + n') 
 
        elif 'incognito mode' in comm: 
            keyboard.press_and_release('Ctrl + Shift + n') 
 
        elif 'new tab' in comm: 
            keyboard.press_and_release('Ctrl + t') 
 
        elif 'control back' in comm: 
            speak("ok sir, giving control back.") 
            break 
 
 
'''   we can use simple function to call the commands , when main method is not exist in the program.. 
def task_Exe(): 
 
 
def dict():  # error in installing pydictionary 
        # pass 
        speak("activated dictionary!") 
        speak("tell me the problem sir") 
        pb=takecommand().lower() 
 
        if 'meaning' in query: 
            pb=pb.replace("what is the") 
 
 
            pb=pb.replace("meaning of") 
            pb=pb.replace("of") 
            result=Diction.meaning(pb) 
            speak(f"the meaning for {pb} is :{result}") 
 
        elif 'antonym' in query: 
            pb=pb.replace("What is the") 
            pb=pb.replace("antonym of") 
            pb=pb.replace("of") 
            result=Diction.antonym(pb) 
            speak(f"the antonym for {pb} is :{result}")    
 
        elif 'synonym' in query: 
            pb=pb.replace("what is the") 
            pb=pb.replace("synonym of") 
            pb=pb.replace("of") 
            result=Diction.synonym(pb) 
            speak(f"the synonym for {pb} is :{result}")  
        speak("dictionary exited..") 
        ''' 
 
def chat(query): 
    global chatHis 
    print(chatHis) 
    openai.api_key = apikey 
    chatHis += f"Nikhil: {query}\n Jarvis: " 
    response = openai.Completion.create( 
        model="text-davinci-003", 
        prompt= chatHis, 
        temperature=0.7, 
        max_tokens=256, 
        top_p=1, 
 
 
 
        frequency_penalty=0, 
        presence_penalty=0 
    ) 
    #todo: Wrap this inside of a  try catch block 
    speak(response["choices"][0]["text"]) 
    chatHis += f"{response['choices'][0]['text']}\n" 
    return response["choices"][0]["text"] 
 
 
def ai(prompt): 
    openai.api_key = apikey 
    text = f"OpenAI response for Prompt: {prompt} \n *************************\n\n" 
 
    response = openai.Completion.create( 
        model="text-davinci-003", 
        prompt=prompt, 
        temperature=0.7, 
        max_tokens=256, 
        top_p=1, 
        frequency_penalty=0, 
        presence_penalty=0 
    ) 
    # todo: Wrap this inside of a  try catch block 
    # print(response["choices"][0]["text"]) 
    text += response["choices"][0]["text"] 
    if not os.path.exists("Openai"): 
        os.mkdir("Openai") 
 
    # with open(f"Openai/prompt- {random.randint(1, 2343434356)}", "w") as f: 
 
 
 
    with open(f"Openai/{''.join(prompt.split('intelligence')[1:]).strip() }.txt", "w") as f: 
        f.write(text) 
 
 
if __name__ == "__main__": 
    wishMe() 
    while True: 
        query = takecommand().lower() 
 
        if 'hi jarvis' in query: 
            speak("Hello sir") 
 
        elif 'you can take break now' in query: 
            speak("ok sir, call me anytime, i am here for you...") 
            exit("thankyou for your time , sir") 
 
        elif 'stop' in query: 
            speak("ok sir, call me anytime, i am here for yoU...") 
            exit("thankyou for your time , sir") 
 
        elif 'search in youtube' in query: 
            speak("ok sir, this is what , i found for your search...") 
            query = query.replace("jarvis", "") 
            query = query.replace("search in youtube", "") 
            web = 'https://www.youtube.com/results?search_query=' + query 
            webbrowser.open(web) 
            speak("done sir.") 
 
        elif 'show me on youtube' in query: 
            speak("ok sir, this is what , i found for your search..") 
            query = query.replace("jarvis", "") 
            query = query.replace("show me on youtube", "") 
            web = 'https://www.youtube.com/results?search_query=' + query 
            webbrowser.open(web) 
            speak("done sir.") 
 
        elif 'search on google' in query: 
 
            speak("ok sir, this is whaT, i found for your search..") 
            query = query.replace("jarvis", "") 
            query = query.replace("search on google", "") 
            pywhatkit.search(query) 
            speak("done sir.") 
 
        elif 'launch' in query: 
            speak("launching...") 
            query = query.replace("jarvis", "") 
            query = query.replace("launch", "") 
            # to remove spaces from the website name.. 
            query = query.replace(" ", "") 
            web1 = query.replace("open", "") 
            web2 = web1 
            web3 = 'https://www.' + web2 + '.com' 
            webbrowser.open(web3) 
            speak("ready sir") 
 
        elif 'website' in query: 
            speak("tell me the website name..") 
            name = takecommand() 
            # to remove spaces from the website name.. 
            name = name.replace(" ", "") 
            web = 'https://www.' + name + '.com' 
 
 
            webbrowser.open(web) 
            speak("done sir..") 
 
        elif 'music' in query: 
            music() 
 
        elif 'wikipedia' in query: 
            speak("Searching ...") 
            query = query.replace("jarvis", "") 
            query = query.replace("wikipedia", "") 
            wiki = wikipedia.summary(query, sentences=2) 
            speak(f"According to wikipedia: {wiki}") 
 
        elif 'on whatsapp' in query: 
            whatsapp() 
 
        elif 'screenshot' in query: 
            speak("ok sir, what should i name this file?") 
            get = takecommand().lower() 
            print(get) 
            path = get + ".png" 
            path1 = "C:\\Users\\nikhi\\Pictures\\Screenshots\\"+path 
            k = pyautogui.screenshot() 
            k.save(path1) 
            speak("done sir") 
            speak("you want to see  your screenshot?, sir") 
            get = takecommand().lower() 
            if 'yes' in get: 
                os.startfile("C:\\Users\\nikhi\\Pictures\\Screenshots") 
                speak("here is your screenshot!") 
            if 'no' in get: 
                speak("ok sir, no problem") 
 
 
        elif 'open cmd' in query: 
            # openApplication() 
            speak("opening command prompt, sir") 
            os.system('start cmd')  
 
        elif 'close cmd' in query: 
            speak("working on it , sir") 
            os.system("TASKKILL /F /im cmd.exe") 
            speak("done sir")       
 
        elif 'open notepad' in query: 
            # openApplication() 
            speak("opening notepad, sir") 
            os.system("C:\\Windows\\System32\\notepad.exe")  
            break 
 
        elif 'close notepad' in query: 
            speak("working on it , sir") 
            os.system("TASKKILL /F /im notepad.exe") 
            speak("done sir")               
 
        elif 'open calculator' in query: 
            # openApplication() 
            speak("opening calculator, sir") 
            os.system("C:\\Windows\\System32\\calc.exe")  
 
        elif 'close calculator' in query: 
            speak("working on it , sir") 
            os.system("TASKKILL /F /im calc.exe") 
            speak("done sir")                  
 
        elif 'open chrome' in query: 
 
 
            # openApplication() 
            speak("opening chrome, sir") 
            os.startfile( 
                "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe") 
 
        elif 'close chrome' in query: 
            speak("working on it , sir") 
            os.system("TASKKILL /F /im chrome.exe") 
            speak("done sir") 
 
        # elif 'open youtube' in query: 
            # speak("opening youtube, sir") 
            # os.startfile("C:\\Program Files\\NVIDIA Corporation\\NVIDIA GeForce Experience\\www") 
 
        elif 'close youtube' in query: 
            speak("workinG on it , sir") 
            os.system("TASKKILL /F /im youtube.exe") 
            speak("done sir") 
 
        elif 'open youtube' in query: 
            speak("opening youtube ,sir") 
            webbrowser.open("https://www.youtube.com") 
 
        elif 'take control' in query: 
            # autoYt() 
            # elif 'new tab' in query: 
            #     keyboard.press_and_release('ctrl + n') 
            autoChrome() 
 
        elif 'joke' in query: 
            get = pyjokes.get_joke()   #still working on it.. 
            speak(get) 
 
        elif 'repeat my words' in query: 
            speak("Speak sir..") 
            get = takecommand().lower() 
            speak(f"you said: {get}") 
 
        elif 'map' in query: 
            speak("ok sir, wait a second..") 
            webbrowser.open("https://www.google.com/maps") 
 
        elif 'close map' in query:  # closing one window, and start another one... 
            speak("workinG on it , sir") 
            os.system("TASKKILL /F /im map.exe") 
            speak("done sir") 
 
        elif 'dictionary' in query: 
            dict() 
 
        elif 'alarm' in query: 
            speak("enter the time sir !") 
            time = str(input("Enter the time :")) 
            while(True): 
                current_time = datetime.datetime.now() 
                now = current_time.strftime("%H:%M:%S") 
 
                if now == time: 
                    speak("time to wake up sir!") 
                   # PlaySound("iron.mp3") 
                    speak("alarm closed!") 
 
 
 
 
                if now > time: 
                    break 
 
        elif 'translate' in query: 
            Tran() 
 
        elif 'artificial intelligence' in query: 
            ai(prompt=query) 
        elif "reset chat" in query: 
            chatHis = "" 
            speak("done sir!") 
        else: 
            print("Chatting...") 
            print(chatHis) 
            chat(query) 
 
 
# wishMe() 
# task_Exe()
