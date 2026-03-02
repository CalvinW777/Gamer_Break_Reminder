import time, psutil, tkinter as tk
import tkinter.messagebox


#todo: figure out how to auto inizialize the privacy issue temporarily every time the program is ran, so the user doesent have to do it manually every time, or any time at all.

MY_GAMES = []
file = open("GameNames.txt", "r") 
root = tk.Tk()
root.withdraw()
root.attributes("-topmost", True)


def game_reader():
    running_processes = [
        (p.info['name'] or "").lower()
        for p in psutil.process_iter(['name'])
    ]

    with open("GameNames.txt", "r") as file:
        for game in file:
            game = game.strip().lower()

            if any(game in process for process in running_processes):
                return True

    return False

def time_tracker():
    # Keep the program running: wait for a tracked game to start,
    # then time while it's running, notify as needed and continue processing until one of the games stops running, then return to waiting for a tracked game to start.
    while True:
        print("Waiting for a tracked game to start...")
        # Wait until a tracked game appears
        while not game_reader():
            time.sleep(1)

        print("Tracked game detected — starting timer.")
        start_time = time.time()

            # While the tracked game is running, measure elapsed time
        while game_reader():
            elapsed_time = time.time() - start_time
            if elapsed_time >= 2700:  # Check if configured time has passed
                reminder()
                start_time = time.time()  # Reset the timer after reminding
            time.sleep(1)

        print("Tracked game stopped. Returning to waiting state.")
        break

def reminder():
    root.update()  # Ensure the messagebox appears on top
    response = tk.messagebox.askyesno("Time to Take a Break!", "You've been gaming for 45 minutes. Would you like to take a short break?")
    if response:
        tk.messagebox.showinfo("Break Time", "Great! Take a 5-minute break, stretch, hydrate, go on a walk.")
        
    else:
        tk.messagebox.showinfo("Continue Gaming", "Dont forget to drink water and rest!")
    

def game_maker():
    while True:
        game_name = input(
            "Enter game to be added to save file of trackable games, if a typo is made your game will not be detected ('game', 'start', 'show', 'remove <game>'): "
        )

        if game_name.lower() == "start":
            break

        elif game_name.lower().startswith("remove "):
            game = game_name[7:]

            with open("GameNames.txt", "r") as f:
                lines = f.read().splitlines()

            lines = [g for g in lines if g != game]

            with open("GameNames.txt", "w") as f:
                f.write("\n".join(lines))

            print(f"Removed '{game}'.")

        elif game_name.lower() == "show":
            with open("GameNames.txt", "r") as f:
                for word in f.read().split():
                    print(word)

        else:
            with open("GameNames.txt", "a") as f:
                f.write(game_name + "\n")

