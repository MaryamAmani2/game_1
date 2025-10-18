import random
import math
import datetime


def game():
    number_1 = random.randint(1, 9)
    number_2 = random.randint(1, 9)
    print("first random number is:", number_1)
    print("second random number is:", number_2)
    start = datetime.datetime.now()
    a = int(input("enter power of first number:"))
    power = math.pow(number_1, number_2)
    print("correct power of  first number is:", power)
    end = datetime.datetime.now()
    time_taken = end - start
    print(time_taken)
    if time_taken.seconds < 20 and a == power:
        print("you win")
    else:
        print("you lost")


game()
