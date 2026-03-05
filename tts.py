from gtts import gTTS
import os

texto = "Olá, este é um teste de texto para fala usando Python."

tts = gTTS(text=texto, lang="pt")

arquivo = "fala.mp3"
tts.save(arquivo)

print("Áudio gerado!")

# abre no player padrão do Windows
os.startfile(arquivo)