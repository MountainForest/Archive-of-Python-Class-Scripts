# CIS188_Lab 2.2_FlowControl_AlanLeon
# Author: Alan Leon
# Date: 9/7/25
# CIS 188 - Module 2 Lab
# This program uses input, assignment operators, and if/elif/else structures extensively. For/While loops.
# Implemented nesting as well. Random module used. 
# This programs asks the user for their favorite animals, and weather type, based on that a message relevant to 
# how that animal behaves in that weather is provided. There are a few possibilities the user may see.
# A text adventure game effectively.

# Greets User with an OS related joke naming convention for elevated privilege users
# Requests the SuperUser's name /  nom is french for name

import random # Allows for the randomization of number rolls for animal message actions

print('Hello, SuperUser!')


# While Loop assumes while True user will continue to play the game for all possible animal story trees.
cont_play = True

while cont_play:
    nom = input("What's your name? ")
    
    # Binary yes or no question to commence game.
    print("Do you like silly animals and stories, " + nom + "?") # Forgote to Concatenate not recognized as variable.
    binary = input("Yes or No: ")
    if binary == "Yes":
        print("That's great that you have a sense of humor, "  + nom + "!")
    elif binary == "No":
        print("Well all together we have to continue along, sorry! ")
    else:
        print(" Please cooperate with me.... " + nom + ". Try Yes or No, Otherwise the animal's stories won't be told! ")
# End of the if structure - pleading!
# Started using double quotes as code wouldn't run - revisit of Chapter 1 ensued. - Frustration
         
    # Animal and Weather Request Functions - indent needed (while loop)
    creature = input(' I have a strange  list of silly little animals, which is your favorite ( Red Panda,  Silly Capybara, or Fiery Fennec Fox)?') # Originally had a --the in front name - omitted
    weather = input(' Do you enjoy Sunny Days or Days of Rain? ')

    # Using random.int the panda will move a certain amount of times in accordance to how the animal would behave in th weather.
    if creature == "Red Panda":
        if weather ==  "Sunny Days":
            print("The Red Panda loves bathing in the sun, just like cats!, " + nom + "!")
            times = random.randint(2,5)
            for i in range(times):
                print("Continues stretching and rolling in the warm glow.")
        elif weather == "Days of Rain":
            print("The shy Red Panda hides in the tree as it rains. Watching the skies above, " + nom + "!")
            times = random.randint(1,3)
            for i in range(times):
                print("Raindrops fall . . . ")
    
    elif creature == "Silly Capybara":
        if weather == "Sunny Days":
            print("The Silly Capybara bathes through the waters replete with mandarin oranges to greet its friends. " + nom + "!")
            times = random.randint(1,6)
            for i in range(times):
                print("Splash!Splash!Splash!")
        elif weather == "Days of Rain":
            print("In the pond, as the winds bellow and rains torrent down, the Silly Solitary Capybara, contemplates the rippling of surface as drops fall. ")
            times = random.randint(1,6)
            for i in range(times):
                print('Ta. Ta. Ta. Drops fall on head. ')
    
    elif creature == "Fiery Fennec Fox": 
        if weather == "Sunny Days": # Needed Correction for spacing wasn't running after because of Days being spaced #
            print("The fiery fennec fox blazes throughout the desert sands, across shifting sands and an angry sun!!!  Poor little fox, " + nom ) # Had to debug calling the user's name annoying.
            times = random.randint(1,6)
            for i in range (times):
                print("Fiery Fennec Leaps ᯓ★")
        elif weather == "Days of Rain":
            print("The poor fiery fennec fox has it's flames cast out by the torrential rain, and burrows for warmth and protection in the sands." + " I too hide from the rains, " + nom ) # Recall previous comment
            times = random.randint(1,2)
            for i in range(times):
                print("Ecchk. The little fox digs deeper....")
    
    else:
        print(" I've never heard of that animal, " + creature + " Unfortunately , I don't have a story for it in " + weather + " Sorry! ( • ᴖ • ｡) " + nom + ". " ) # Difficult line to debug due to text
    
    #Ends if Structure

    # For/While Loop - To continue playing
    again = input ("Would you like see the other animal's stories? Yes or No: ")
    if again == "No":
        cont_play = False
        print("Thank you for joining me on this story adventure, " +  nom +  ". There's always more silly creatures to tell stories about and you should make your own! Bye! ദ്ദി(˵ •̀ ᴗ - ˵ ) ✧")

        




