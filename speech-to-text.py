import speech_recognition as sr

# create recognizer object
r = sr.Recognizer()

# open microphone
with sr.Microphone() as source:
    print("Speak something...")
    # reduce background noise
    r.adjust_for_ambient_noise(source)
    
    # record audio
    audio = r.listen(source)

try:
    print("Recognizing...")
    
    # convert speech to text
    text = r.recognize_google(audio)
    
    print("You said:", text)

except sr.UnknownValueError:
    print("Sorry, could not understand the audio")

except sr.RequestError as e:
    print("Error connecting to service:", e)