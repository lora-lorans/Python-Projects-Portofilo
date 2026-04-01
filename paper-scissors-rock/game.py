#paper,scissors,rock game 2022
import random
import colorama
from colorama import Fore

while True:
	user_choice= input(Fore.GREEN+ "Enter a choice(rock, paper, scissors ):  ")
	possible_options= ['rock', 'paper', 'scissors']
	machine_choice= random.choice(possible_options)
	#print(" You chose " + user_choice + " the machine chose " + machine_choice + ".")
	print(f"\nYou chose {user_choice}, machine chose {machine_choice}.")
	if user_choice == machine_choice: 
		print(Fore.GREEN + "\tBoth selected " + user_choice + ".")
	elif user_choice == "rock":
		if machine_choice == "scissors":
			print(Fore.BLUE +"\tRock smashes scissors. U win.")
		else:
			print(Fore.RED +"\tPaper covers rock. U lose.")
	elif user_choice == "paper":
		if machine_choice == "rock":
			print(Fore.BLUE +"\tPaper covers rock. U win.")
		else:
			print(Fore.RED +"\tScissors cuts paper. U lose.")
	elif user_choice == "scissors":
		if machine_choice == "paper":
			print(Fore.BLUE +"\tScissors cuts paper. U win.")
		else:
			print(Fore.RED +"\tRock smashes scissors. U lose.")
	play_again= input(Fore.GREEN+ "Do you want to play again (y/n): ")
	if play_again.lower() != "y":
		break
print("GOOD JOB")
