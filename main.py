import pygame
import os
from tkinter import *
from tkinter import messagebox

pygame.init()
pygame.mixer.init()

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Musualizer')

music_folder = "music"
scene_folder = "scenes"
asset_folder = "assets"
mp3 = [file for file in os.listdir(music_folder) if file.endswith(".mp3")]
py = [file for file in os.listdir(scene_folder) if file.endswith(".py")]
assets = [file for file in os.listdir(asset_folder) if file.endswith(".png")]

class Button():
    def __init__(self, x, y, img, scale):
        width = img.get_width()
        height = img.get_height()
        self.img = pygame.transform.scale(img, (int(width * scale), int(height * scale)))
        self.rect = self.img.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False

    def draw(self):
        action = False
        pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                action = True
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False
        screen.blit(self.img, (self.rect.x, self.rect.y))

        return action

def main():

    start_img = pygame.image.load(os.path.join(asset_folder, assets[0])).convert_alpha()
    exit_img = pygame.image.load(os.path.join(asset_folder, assets[1])).convert_alpha()

    start_button = Button(55, 300, start_img, 12)
    exit_button = Button(450, 300, exit_img, 12)
    
    run = True
    while run:

        if not mp3: # check to see if any .mp3 files exist in music folder
            title = ("No music files found!")
            message = ("Please insert at least one .mp3 file in the music folder, then relaunch the program.")
            
            Tk().wm_withdraw()
            messagebox.showerror(title, message)
            break

        """ if not py: # check to see if any visualizer files exist in scenes folder
            title = ("No scene files found!")
            message = ("Please insert at least one scene file (in .py) in the music folder, then relaunch the program.")
            
            Tk().wm_withdraw()
            messagebox.showerror(title, message)
            break """
        
        screen.fill((0, 0, 0))

        if start_button.draw() == True:
            play_music(music_folder, mp3)
        if exit_button.draw() == True:
            run = False

        for event in pygame.event.get(): # main game loop
            if event.type == pygame.MOUSEBUTTONDOWN:
                print(event)
            if event.type == pygame.QUIT:
                run = False

        pygame.display.update()

        """ print("-------TESTING-------")
        print("welcome to the musualizer terminal! this is before we add any visuals.")

        for index, song in enumerate(mp3, start=1):
            print(f"{index}. {song}")

        user_input = input("Press G to start playing the songs (or Q to quit): ")

        if user_input.upper() == "Q":
            print("Bye!")
            break

        elif user_input.upper() == "G":
            play_music(music_folder, mp3)

        elif user_input.upper() not in ("Q", "G"):
            print("Please enter a valid keystroke.")
            continue # in case u forget highlight and press shift alt a to uncomment """

def play_music(music_folder, mp3):

    skipb_img = pygame.image.load(os.path.join(asset_folder, assets[2])).convert_alpha()
    pause_img = pygame.image.load(os.path.join(asset_folder, assets[3])).convert_alpha()
    play_img = pygame.image.load(os.path.join(asset_folder, assets[4])).convert_alpha()
    stop_img = pygame.image.load(os.path.join(asset_folder, assets[5])).convert_alpha()
    skipf_img = pygame.image.load(os.path.join(asset_folder, assets[6])).convert_alpha()

    skipb_button = Button(85, 300, skipb_img, 8)
    pause_button = Button(170, 300, pause_img, 8)
    play_button = Button(290, 300, play_img, 12)
    stop_button = Button(420, 300, stop_img, 8)
    skipf_button = Button(510, 300, skipf_img, 8)

    for song in mp3:
        file_path = os.path.join(music_folder, song)

        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()

        """ print(f"Now playing: {song}") # idea: add text that scrolls like a marquee displaying the song title.
        print("Commands: (P)ause, (R)esume, (S)top, (N)ext Track: ") """

        last_song_check = mp3[-1]

        playing = True
        while playing:
            screen.fill((0, 0, 0))

            skipb_button.draw()
            pause_button.draw()
            play_button.draw()
            stop_button.draw()
            skipf_button.draw()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()

            pygame.display.update()

        """ while True: 
            command = input("> ").upper()

            if command == "P":
                pygame.mixer.music.pause()
                print("Song Paused.")
            elif command == "R":
                pygame.mixer.music.unpause()
                print("Song Resumed.")
            elif command == "S":
                pygame.mixer.music.stop()
                print("Music Stopped.")
                return
            elif command == "N":
                index = (index + 1) % len(mp3)
                break
            else:
                print("Not a valid keystroke.") """

        for x in mp3: # this is so that when the last index of the list is surpassed, playback is stopped.
            if x <= last_song_check:
                pygame.mixer.music.stop()


if __name__ == "__main__":
    main()