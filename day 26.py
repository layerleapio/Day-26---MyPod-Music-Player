import pygame
import os
import time

# Initialize pygame mixer
pygame.mixer.init()

# Load the audio file
# Make sure the file is in the same folder or use the full path
audio_file = "audio.wav"  # or "audio.mp3"
pygame.mixer.music.load(audio_file)

# Functions
def play():
    if not pygame.mixer.music.get_busy():  # If not already playing
        pygame.mixer.music.play(-1)  # Loop indefinitely
    else:
        pygame.mixer.music.unpause()
    print("Music playing...")

def pause():
    pygame.mixer.music.pause()
    print("Music paused.")

def stop():
    pygame.mixer.music.stop()
    print("Music stopped.")

# Main menu loop
while True:
    # Clear screen (works on Windows/Mac/Linux)
    os.system('cls' if os.name == 'nt' else 'clear')

    print("=== MyPod Music Player ===")
    print("1. Play / Resume")
    print("2. Pause")
    print("3. Stop")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        play()
        time.sleep(1)
    elif choice == "2":
        pause()
        time.sleep(1)
    elif choice == "3":
        stop()
        time.sleep(1)
    elif choice == "4":
        stop()  # Stop music before exiting
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
        time.sleep(1)
