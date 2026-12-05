import pygame
import os

def main():

    pygame.mixer.init()

    music_folder = "music"
    mp3 = [file for file in os.listdir(music_folder) if file.endswith(".mp3")]


    while True:

        if not mp3:
            print("No files found!")
            break

        print("-------TESTING-------")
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
            continue

def play_music(music_folder, mp3):

    for song in mp3:
        file_path = os.path.join(music_folder, song)

        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()

        print(f"Now playing: {mp3}")
        print("Commands: (P)ause, (R)esume, (S)top, (N)ext Track: ")

        last_song_check = mp3[-1]

        while True: 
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
                break
            else:
                print("Not a valid keystroke.")

        for x in mp3:
            if x <= last_song_check:
                pygame.mixer.music.stop()


if __name__ == "__main__":
    main()