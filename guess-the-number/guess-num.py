#GUESS THE NUMBER GAME 2023
import random
from colorama import Fore

top_of_range= input(Fore.MAGENTA+"Enter top of range: ")
if top_of_range.isdigit():
    top_of_range=int(top_of_range)
    if top_of_range <= 0:
        print(Fore.RED + "Please eneter a number greater than 0")
        quit()
else:
    print(Fore.RED+ "enter a number next time")
    quit()

random_number= random.randint(0, top_of_range)
guesses=0

while True:
    guesses+=1
    guess_number= input(Fore.MAGENTA+ "Make a guess: ")
    if guess_number.isdigit():
        guess_number=int(guess_number)
    else:
        print(Fore.RED+"enter a number next time.")
        continue
    if guess_number== random_number:
        print(Fore.GREEN+"you got it!")
        break
    elif guess_number > random_number:
        print(Fore.RED+"The number is less than this")
    else:
        print(Fore.RED+"The number is bigger than this")
        
print(Fore.YELLOW+"You got it in ", guesses, "guesses")
 

    
