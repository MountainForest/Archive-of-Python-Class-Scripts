# CIS 188_AlanLeon_Lab8_InputValidation
# Author: Alan Leon
# Date: 11/6/25
# The program uses pyinput plus primarily as it's imported module.
# Revoling mostl around input vsalidation for th user, calculating
# the total price of the pizza, and displaying the final cost.
# A greeting() function, printSummary() function, getPizza() function,
# displayallpizza() function, howManyAndCalc(), theOrder() and the main() to initiate.

# Will preface this was a pain, I attempted to combine the
# code in class, with initial plannings I had, it was such a mess in mind
# and needed to be split into many functions.
'''
# Initial Planning

# This porgram will ask users for sandwhich preferences. input()Menu use for bread
# protein types, and cheese.
# inputYesNo() is used to request a cheese type.
# inputYesno() to request vegetable condiments.
# inputInt() to ask the quantity of sandwhiches.

# Program requirements.
# InputValidation with no traceback erros.
# Custom functions. No limit bare minimum of one.
# Data structures with lists and dictionaires.
# Organizaional comments.
#import pyinputplus 

#reply = pyinputplus.inputInt('Please enter a whole number:')
#yesOrno = pyinputplus.inputYesNo('Enter yes or no:')
#print(reply,yesOrno)
'''

import pyinputplus as pyip

def greeting():
    print('Welcome to Mama Mia Mario\'s Content Copyrighted'
          + '\n*******************Pizzeria*********************')
    print('Here we can make your extreme pizza,topping by topping!')
    print('-'*2*10*3) # # fun with formatting, floats do not work

def printSummary(key,value): # prints items
    print(key + ':'+ str(value))

# This function has a dictionary stored with keys(ingredients) & values(prices)
# First chooses crust type, then sauce, then cheese. How creative.
# After each topping selection there is an if/whle structure to select more or
# not.
# The user is then requested for the number being a min of 1 .
# price is calculated and dictionary of order returned.
# split into separate functions
def getMyPizzaLoser():
    leCrust = {'Crispy Thin':4.00 ,
               'Thick': 4.50,
               'Cheese Stuffing':5.50}
    spicySauces = {'Tomatoe base':1.00,
                   'Chimken Alfredo':1.25,
                   'Super Pesto': 1.50}
    queso =  {'mozzzzzarella':1.25,
              'cheedahh':1.50, # not insensitive
              'Vegan or I can\'t believe it\'s not cheese.':1.75} # have had, awfuL TASTING
    superToppings ={'Pepperoni':1.00,
                    'Mushroom':.75,
                    'Onion':.50,
                    'Bacon':1.25,
                    'Olive':.75}

    print('Choose crust:')
    leCrustChoice = pyip.inputMenu(list(leCrust.keys()), lettered=True)

    print('Choose your sauce:')
    spicySaucesChoice = pyip.inputMenu(list(spicySauces.keys()), lettered=True)

    print('Choose the cheese:')
    quesoChoice = pyip.inputMenu(list(queso.keys()), lettered=True)
                                   

# The request for toppings - in class example guide - so confusing so much
# In class just literally typed out the same stuff
    print('Want some toppings???')
    iWantToppings = pyip.inputYesNo('Yes or No:') # don't need .lower , pyinput handles it
    theToppings = []
    if iWantToppings == 'yes':
        yess = 'yes'
        while yess == 'yes': # why more toppings, why more anything
            print('Choose le topping:\n')
            toppingChoice = pyip.inputMenu(list(superToppings.keys()),lettered=True)
            theToppings.append(toppingChoice)
            yess = pyip.inputYesNo('Want more toppings...Yes or No:')
    return leCrustChoice, spicySaucesChoice, quesoChoice, leCrust, spicySauces, superToppings, theToppings, queso
    # vAriables need to be global otherwise other functions do not work 

# The pizzas user will request, and price calculation,
# lines 89 and 94/95 would not run until expected order was alligned
# returned values must match set parameters.
# for topping keeps adding each price after each new topping 
def howManyAndCalc(leCrustChoice, spicySaucesChoice, quesoChoice, leCrust,
                   spicySauces,superToppings,theToppings,queso):
    howMany = pyip.inputInt('How many pizzas???( 1 minimum to order):', min=1)
    total = leCrust[leCrustChoice] + spicySauces[spicySaucesChoice] + queso[quesoChoice]
    for topping in theToppings:
        total += superToppings[topping] #wouldnt loop
    total = (total * howMany)

    #           
    return{
        'Crust': leCrustChoice,
        'Sauce': spicySaucesChoice,
        'Cheese': quesoChoice,
        'Toppings': theToppings if # Checks for topping otherwise returns 0
                    theToppings else'0' ,
        'How Many Pizzas?': howMany,
        'Total': '$' + str(total)
        }
# This functions prints a reciept statement, and the key/value pair
# from the user's order. 
def theOrder(yourOrder):
    print('The BIG ORDER:\n'+ '-' * 20)
    for key, value in yourOrder.items():
        printSummary(key,value)
        
def main():
    greeting() #1. hello
    choices = getMyPizzaLoser() #2.user selection given then dictionary 
    orderNow = howManyAndCalc(*choices) #3.Totals given user choices - * only way to solve show all items tuple - w3schoola - tracebackError
    theOrder(orderNow)#4.prints
main()
                                       
