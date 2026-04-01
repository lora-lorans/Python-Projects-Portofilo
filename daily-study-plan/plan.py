#write ur daily plan using python script 2025
import datetime
from colorama import Fore

dict={}
lines=1
index=1
print(Fore.WHITE+ "______________DAYILY STUDY PLAN______________\n Enter (q / quit / exit) to close the program\n_____________________________________________" )

while True:
    tasks=input(Fore.BLACK+ str(lines)+ "- " )
    if tasks.isdigit():
        print(Fore.RED+"You entered a digit. Exiting the app...\n")
        break  
    
    if tasks in ['q', 'quit','exit' ]:
        print(Fore.GREEN+ "This is your daily routine: ")
        for key, values in dict.items():
            key=str(key)
            print(Fore.BLUE+ key, values)
            #print(f"{key}: {value}")
            
            
        askyesno=input("\n"+Fore.WHITE+"Do you wanna change something? if yes enter 'yes' otherwise enter 'no': ")
        if askyesno.lower() =='yes':
            askedit=input(Fore.WHITE+"Enter the number of the task you want to change: " )
            # If the input is a valid task number, allow editing
            if askedit.isdigit() and int(askedit) in dict:
                askedit = int(askedit)
                # Get the new task from the user
                editit = input(Fore.WHITE+"Enter the new task: ")
                
                dict[askedit]= editit
            print(Fore.GREEN+"Updated tasks:")
            for key, values in dict.items():
                key=str(key)
                print(Fore.BLUE+ key, values)
            print(Fore.GREEN+"Exiting the program...")  
            break
            
        else:
            print(Fore.GREEN+"You choosed exit from the app. Exiting the program.")
            break   
           
    dict[index]=tasks  
    lines+=1
    index+=1
    
current_date = datetime.datetime.now().strftime("%Y-%m-%d")  # Format as YYYY-MM-DD
# Create a filename with the current date
filename = f"file_{current_date}.txt"
with open(filename, 'w') as f_object:
    f_object.write("______________DAILY STUDY PLAN______________\n")  
    f_object.write("Your tasks for today are:\n")
    for key, val in dict.items():
        f_object.write(str(key)+ '>> '+ val+ "\n") 
    
print(Fore.GREEN+"Your daily routine has been saved as " + filename) 
