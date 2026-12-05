import pygame
import os

def main():

    pygame.mixer.init()

    music_folder = "music"
    mp3 = [file for file in os.listdir(music_folder) if file.endswith(".mp3")]

    print(mp3)

if __name__ == "__main__":
    main()