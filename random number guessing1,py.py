import random
import speech_recognition as sr
import pyttsx3
from colorama import init, Fore, Back, Style

# Initialize colorama
init(autoreset=True)

# Initialize text‑to‑speech engine
engine = pyttsx3.init()
# Optionally you can adjust voice/rate
voices = engine.getProperty('voices')
if voices:
    engine.setProperty('voice', voices[0].id)  # pick first voice
engine.setProperty('rate', 150)  # speed, you can adjust

def speak(text: str):
    """Speaks text and also prints it (in coffee/cream colours)."""
    print(Fore.LIGHTYELLOW_EX + Back.BLACK + "Bot: " + text)
    engine.say(text)
    engine.runAndWait()

def listen() -> str:
    """Listens via microphone and returns recognized text (lowercased)."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print(Fore.CYAN + "Listening... (please speak)")
        # adjust for ambient noise:
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except sr.WaitTimeoutError:
            print(Fore.RED + "Listening timed out. Try again.")
            return ""
    try:
        result = r.recognize_google(audio, language='en-US')
        print(Fore.LIGHTYELLOW_EX + Back.BLACK + f"You said: {result}")
        return result.lower()
    except sr.UnknownValueError:
        print(Fore.RED + "Sorry, I did not understand that.")
        return ""
    except sr.RequestError as e:
        print(Fore.RED + f"Could not request results; {e}")
        return ""

def guessing_game(normal: bool = True, with_hints: bool = False, voice_input: bool = False):
    """
    Runs a number guessing game.
    normal: if True, basic guess between bounds.
    with_hints: if True, give hints whether the guess is close.
    voice_input: if True, accept guesses via voice.
    """
    number = random.randint(1, 100)
    attempts = 0
    lower = 1
    upper = 100

    title = "Number Guessing Game"
    print(Style.BRIGHT + Fore.MAGENTA + Back.LIGHTWHITE_EX + f"=== {title} ===")
    print(Fore.LIGHTBLACK_EX + Back.LIGHTWHITE_EX + "Guess a number between 1 and 100.")

    speak("I have chosen a number between one and one hundred. Try to guess it.")

    while True:
        attempts += 1
        if voice_input:
            guess_text = listen()
            if not guess_text:
                continue  # could not get guess
            # try parsing number
            try:
                guess = int(guess_text)
            except ValueError:
                print(Fore.YELLOW + "That was not a number. Please say a number.")
                speak("That was not a number. Please say a number.")
                continue
        else:
            guess_text = input(Fore.LIGHTYELLOW_EX + "Enter your guess: ")
            if not guess_text.isdigit():
                print(Fore.YELLOW + "Please enter a valid number.")
                continue
            guess = int(guess_text)

        if guess < lower or guess > upper:
            print(Fore.YELLOW + f"Please guess within the range {lower} to {upper}.")
            speak(f"Please guess within the range {lower} to {upper}.")
            continue

        if guess < number:
            print(Fore.BLUE + "Too low.")
            speak("Too low.")
            if with_hints:
                dist = number - guess
                if dist <= 5:
                    speak("You are very close!")
            # Optionally you can shrink range
            lower = max(lower, guess + 1)
        elif guess > number:
            print(Fore.BLUE + "Too high.")
            speak("Too high.")
            if with_hints:
                dist = guess - number
                if dist <= 5:
                    speak("You are very close!")
            upper = min(upper, guess - 1)
        else:
            print(Fore.GREEN + f"Congratulations! You guessed it in {attempts} attempts.")
            speak(f"Congratulations! You guessed it in {attempts} attempts.")
            break

def chatbot_mode():
    """
    A simple chatbot loop; responds to basic text or voice commands,
    can start guessing game etc.
    """
    print(Style.BRIGHT + Fore.MAGENTA + Back.LIGHTWHITE_EX + "=== Chatbot Mode ===")
    speak("Chatbot mode active. You can say or type commands. Type 'play' to start guessing game, 'voice play' to start with voice input, or 'exit' to quit.")

    while True:
        user_input = input(Fore.LIGHTYELLOW_EX + "You: ").strip().lower()
        if user_input == "":
            # maybe try voice
            continue
        if "exit" in user_input:
            speak("Goodbye!")
            break
        elif user_input == "play":
            guessing_game(normal=True, with_hints=False, voice_input=False)
            speak("Back to chatbot mode.")
        elif user_input == "play hint" or user_input == "play hints":
            guessing_game(normal=True, with_hints=True, voice_input=False)
            speak("Back to chatbot mode.")
        elif user_input == "play voice":
            guessing_game(normal=True, with_hints=False, voice_input=True)
            speak("Back to chatbot mode.")
        elif "hello" in user_input or "hi" in user_input:
            speak("Hello there! How can I help?")
        else:
            speak("I didn't understand that. Try 'play', 'play hint', 'play voice', or 'exit'.")

def main():
    print(Style.BRIGHT + Fore.MAGENTA + Back.LIGHTWHITE_EX + "=== Welcome: Number Guess & Chatbot ===")
    print(Fore.LIGHTWHITE_EX + Back.BLACK + "Colour theme: coffee & cream.")
    print(Fore.CYAN + "Options:")
    print(Fore.LIGHTYELLOW_EX + "1. Normal Guessing Game")
    print(Fore.LIGHTYELLOW_EX + "2. Guessing Game with Hints")
    print(Fore.LIGHTYELLOW_EX + "3. Chatbot Mode")
    print(Fore.LIGHTYELLOW_EX + "4. Voice Input Mode Guessing Game")
    print(Fore.LIGHTYELLOW_EX + "5. Exit")

    while True:
        choice = input(Fore.LIGHTYELLOW_EX + "Enter option number: ").strip()
        if choice == "1":
            guessing_game(normal=True, with_hints=False, voice_input=False)
        elif choice == "2":
            guessing_game(normal=True, with_hints=True, voice_input=False)
        elif choice == "3":
            chatbot_mode()
        elif choice == "4":
            guessing_game(normal=True, with_hints=False, voice_input=True)
        elif choice == "5":
            speak("Bye!")
            break
        else:
            print(Fore.RED + "Invalid choice. Please select 1‑5.")

if __name__ == "__main__":
    main()
