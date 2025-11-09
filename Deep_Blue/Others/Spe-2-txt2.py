import speech_recognition as sr

filename = 'HelloHello.wav'

r1 = sr.Recognizer()

with sr.AudioFile(filename) as source:
    r1.adjust_for_ambient_noise(source)

      # print("converting Audio File to Text....")

    audio_data = r1.record(source)

    try:
        text = r1.recognize_google(audio_data)
        print(text)
    except:
        print('Sorry could not recognize your voice')
