import pygame
import os

def main():

    pygame.mixer.init()

    music_folder = "music"
    if os.path.isdir(music_folder):
        print("hey this works!")

if __name__ == "__main__":
    main()