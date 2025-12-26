import random
playing = True
number = str(random.randint(10,20))
print("I will genarate a number from 10-20, and you have to guess the number one digit at a time")
print("The game ends when you get 1 hero")
while playing:
    guess = input("Give me your best guess: ")
    if number == guess:
        print("you win the game")
        print("The number was",number)
        break
    else:
        print("The guess isn't right. Try again")