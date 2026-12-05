import pygame
import os

def main():

    pygame.mixer.init()

    music_folder = "music"
    mp3 = [file for file in os.listdir(music_folder) if file.endswith(".mp3")]

    if not mp3:
        print("There are no .mp3 files found!")

    while True:
        print("-------TESTING-------")
        print("welcome to the musualizer terminal! this is before we add any visuals.")

        for index, song in enumerate(mp3, start=1):
            print(f"{index}. {song}")

        user_input = input("Press P to start playing the songs (or Q to quit): ")

        if user_input.upper() == "Q":
            print("Bye!")
            break

        if user_input.upper() not in ("Q", "P"):
            print("Please enter a valid keystroke.")
            continue

if __name__ == "__main__":
    main()