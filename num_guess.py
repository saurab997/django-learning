

#requires python 3.14 and lower versions 

from random import randint
import subprocess

def game():
    try:
        comp_guess = randint(0,101)
        count = 0 

        user_guess = int(input("enter a number between 0 to 100 to check if it matches with the computer's guess: "))

        while user_guess != comp_guess:
            if user_guess > comp_guess:
                user_guess = int(input("choose a smaller number"))
            elif user_guess < comp_guess:
                user_guess = int(input("choose a bigger number"))   
            count += 1
            if count == 10:
                subprocess.run("shutdown -s -t 2")

        print(f"You guessed {comp_guess} in {count+1} tries")

    except KeyboardInterrupt:
        print("You cannot cancel the game!!! Shutting down in 5 seconds...")
        subprocess.run("shutdown -s -t 5")

if __name__ == "__main__": # only calls game() if this file is executed , else if the file is imported from other file, then the game() function won't get called.
    print("I am the test line !!!")
    game()