from googletrans import Translator

translator = Translator()

text = input("Enter text: ")
source_lang = input("Source language (e.g. bn, fr, hi): ")
target_lang = input("Target language (e.g. en, fr, hi): ")

translated = translator.translate(text, src=source_lang, dest=target_lang)

print("Translated text:", translated.text)
