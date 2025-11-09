import speech_recognition as sr


def speechconvert(filename):
    r1 = sr.Recognizer()
    with sr.AudioFile(filename) as source:
        r1.adjust_for_ambient_noise(source)
        audio_data = r1.record(source)
        try:
            text = r1.recognize_google(audio_data)
            return text
        except:
            return 'Sorry could not recognize your voice'
