# CIS Lab 2.1 PseudoCode
# Author: Alan Leon
# Date: 9/7/25
# CIS 188 - Module 2 Lab
# This program uses input, assignment operators, and if/elif/else structures extensively. Implemented nesting as well.
# This programs asks the user for their favorite animals, and weather type, based on that a message relevant to 
# how that animal behaves in that weather is provided. There are a few possibilities the user may see.
# Have to think on how to have the design structures react based on each one's prior input.Looks weird to me. 
# This reads more like a creative writing project at this point. :/ .  Maybe a choose your own adventure digital book. 

# Wanted to add a third response to the binary one - ' I don't know ' - don't know how to structure with if/elif/else. 
# Hard to put into words.
Example -  Yes or No response -  With appropiate message
Example - The Fennec Fox -  In the hot Desert -  Displaying Desert message
                            In the rains -  Displaying Rain message

# Greets User with an OS related joke naming convention for elevated privilege users
# Requests the SuperUser's name /  nom is french for name 
# Elaborates on the structure

 print('Hello, SuperUser!')
 nom = input('What's your name? ')

 # Initial Design Structure Function - expects a binary answer with greeting
 Display a a warm message + nom + binary input for yes or no
 print('Do you like silly animals and stories, + nom + ?')
 binary = input( 'Yes or No: ') 
 # If the user inputs yes or no
 Display two of possible messages 

 If - binary yes
 Display - print = ('That's great that you have a sense of humuor + nom + ? ')
 Elif - binary no
 Display - print = ('Well all together we have to continue along, sorry! ')
 Else - binary -  non-relevant answer 
 Display - " Please cooperate with me.... " + nom + "Try Yes or No, Otherwise the animal's stories won't be told! "

 # Ends if structure

# Animal and Weather Requestion Functions
Display " I have a strange a list of silly little animals, which is your favorite (The Red Panda, The Silly Capybara, or The Fiery Fennec Fox)?"
Input The Creature
Display " Do you enjoy Sunny Days or Days of Rain? "
# Second Design Structure - The Animal Behavior in Response to Weather Preferences
# The way I found to functionally do this without using other coding techniques, was to nest and if funciton inside another one.
# The first if statement checks for the "animal"
# The if block inside only runs if the condition is met, and checks the weather type displaying, the appropiate message if so.
# A tertiary Elif block is required as we have three animal options.

Red Panda Section
# Checks for animal " The Red Panda"
# If the weather is sunny days, a relevant sunny response is provided.
# Elif the weather is days of rain, a relevant rainy response based on behavior is provided. 
If creature == "The Red Panda ":
    If weather == "Sunny Days ": 
        Display " The Red Panda loves bathing in the sun, just like cats!," + nom + "!"
    Elif weather == "Days of Rain ":
        Display "The shy Red Panda hides in the tree as it rains. Watching the skys above, " + nom + "!"

Elif creature == " Silly Capybara :
    If weather == "Sunny Days ":
        Display "The Silly Capybara bathes throught the waters replete with mandarin oranges to greet it's friends. " + nom + '!'
    Elif weather == "Days of Rain ":
        Display "In the pond, as the winds bellow and rains torrent down, the Silly Solitary Capybara, contemplates the rippling of surface as drops fall. " 

Elif creature == "Fiery Fennec Fox " 
    If weather == "Sunny Days ":
        Display "The fiery fennec fox blazes throught the desert sands, across shifting sands and an angry sun!!! " "Poor little fox, " + nom
    Elif weather == "Days of Rain ":
        Display "The poor fiery fennec fox has it's flames cast out by the torrential rain, and burrows for warmth and protection in the sands." + " I too hide from the rains, " + nom

Else:
    Display " I've never heard of that animal, " + creature + " Unfortunately , I don;t have a story for it in " + weather + " Sorry! ( • ᴖ • ｡) " + nom + ". " 

# Ends if structure.

# End goodbye message

Display "Thank you for joining me on this story adventure, " +  nom +  " There's always more silly creatures to tell stories about and you should make your own! Bye! ദ്ദി(˵ •̀ ᴗ - ˵ ) ✧"