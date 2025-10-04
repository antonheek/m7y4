import sounddevice as sd
from googletrans import Translator
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr

duration = 5  # секунды записи
sample_rate = 44100

print("Игра переведи-ка") 
a = input(str("Выбери уровень сложности!(Легкий,Средний,Сложный)")).lower
words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
} 
print("Произнесите слово!")
recording = sd.rec(
  int(duration * sample_rate), # длительность записи в сэмплах
  samplerate=sample_rate,      # частота дискретизации
  channels=1,                  # 1 — это моно
  dtype="int16")               # формат аудиоданных
sd.wait()  # ждём завершения записи

wav.write("output.wav", sample_rate, recording)
print("Запись завершена, теперь распознаём...")
def translate_text(lang_speech, lang_trans):
    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.record(source)
        try:
            text = recognizer.recognize_google(audio, language=lang_speech)
            print("Ты сказал:", text)
            translator = Translator()
            translated = translator.translate(text, dest=lang_trans) 
            print("🌍 Перевод на английский:", translated.text)
        except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
            print("Не удалось распознать речь.")
        except sr.RequestError as e:             # - если нет интернета или API недоступен
            print(f"Ошибка сервиса: {e}")
translate_text("ru-RU","en")
recognized_text = translate_text()

selected_word = translate_text(language="en-US")
if recognized_text:
    if recognized_text == selected_word. lower():
        print("Молодец, ты справился!")
    else:
        print(f"Правильный ответ: {selected_word}. Ты сказал:{recognized_text}. Попробуй ещё раз!")
else:
    print("Не удалось распознать речь. Попробуйте еще раз.")


