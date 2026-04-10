from googletrans import Translator

translator = Translator()

text = input("Enter text: ")
translated = translator.translate(text, dest='hi')  # Hindi example

print("Translated text:", translated.text)