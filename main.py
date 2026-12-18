import random

#TODO: Create a letter using starting_letter.txt
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

with open("C:/Users/Grego/Desktop/Learning/Python training/Intermediate/Mail+Merge+Project+Start/Mail Merge Project Start/Input/Letters/starting_letter.txt") as file_1:
    text=file_1.read(-1)
    print(text)
with open("C:/Users/Grego/Desktop/Learning/Python training/Intermediate/Mail+Merge+Project+Start/Mail Merge Project Start/Input/Names/invited_names.txt") as file_2:
    guests=file_2.read()
    guests_stripped=guests.strip()
    print(guests_stripped)

avatars=["Aang","Zuko","Appa","Katara","Sokka","Momo","Uncle Iroh","Toph"]
for recipient in avatars:
    with open(f"C:/Users/Grego/Desktop/Learning/Python training/Intermediate/Mail+Merge+Project+Start/Mail Merge Project Start/Output/ReadyToSend/letter_for_{recipient}.txt", mode="w") as letters:
        #for avatar in avatars:
        letters.write(text.replace("[name]",str(recipient)))




