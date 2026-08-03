import speech_recognition as sr
import pyttsx3
from deep_translator import GoogleTranslator

def speak(text, ianguage="en"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')
    
    if len(voices) > 1:
        engine.setProperty('voices',voices[0].id )
    else:
        engine.setProperty('voices',voices[1].id )
        
    engine.say(text)
    engine.runAndWait()

def speech_to_text():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Please speak now in English...")
        audio = recognizer.listen(source)
        
    try:
        print("🔄 Recognizing speech...")
        text = recognizer.recognize_google(audio, language="en-US")
        print(f"✅ You said: {text}")
        return text
    
    except sr.UnknownValueError:
        print("❌ Could not understand the audio.")
    
    except sr.RequestError as e:
        print(f"❌ API Error: {e}")
        return ""

def translate_text(text, target_language = "fr"):
    try:
        translated = GoogleTranslator(source='auto', target=target_language).translate(text)
        print(f"🌍 Translated text: {translated}")
        return translated
    except Exception as e:
        print(f"❌ Translation Error: {e}")
        return ""

def display_language_options():
    print("\n🌐 Available translation languages:")
    print("1. Chinese (zh-CN)")
    print("2. French (fr)")
    print("3. German (de)")
    print("4. Latin (la)")
    print("5. Spanish (es)")
    print("6. Hindi (hi)")
    print("7. Japanise (ja)")
    print("8. Arabic (ar)")
    
    choice = input("\nPlease select the target language number (1-8): ")
    
    language_dict = {"1": "zh", 
                     "2": "fr", 
                     "3": "de", 
                     "4": "la", 
                     "5": "es", 
                     "6": "hi", 
                     "7": "ja", 
                     "8": "ar"}
    
    return language_dict.get(choice, "fr")

def main():
    target_language = display_language_options()
    original_text = speech_to_text()
    
    if original_text:
        translated_text = translate_text(original_text, target_language)
    if translate_text:
        print(f"\n✅ Final Translation: {translated_text}")
        speak(translated_text)
        print("\n 🔊Translation spoken out!")
        
if __name__ == "__main__":
    main()