from gtts import gTTS
import os

fi = open("SteveJobs1.txt", "r")
myText = fi.read().replace("\n", " ")

language = 'en'

output = gTTS(text=myText, lang=language, slow=False)

output.save("output.mp3")
fi.close()
os.system("start output.mp3")
