def input_range():

    while True:

        Lower = int(input("Enter Lower Bound: "))
        Upper = int(input("Enter Upper Bound: "))

        if Lower <= Upper:
            return Lower, Upper    
        else:
            print("Lower bound cannot be greater than Upper bound. \n Re-enter")
        
    



def input_number():
    while True:

        try:
            num = int(input("Enter your guess: "))
            # print(f"{num} entered")
            return num
        except ValueError:
            print("Please enter a valid integer")

def guess_the_number():
    import math
    import random

    
    Lower,Upper = input_range()
    RandomNumber = random.randint(Lower, Upper)
    
    
    max_guess = math.ceil(math.log2(Upper - Lower + 1))
    print(f"Guess a number between {Lower} and {Upper}. You have {max_guess} attempts")

    for i in range(max_guess):
        num = input_number()
        if num == RandomNumber:
            print(f"Your guess is correct. ")

            return
        
        elif num > RandomNumber:
            print(f"Too High. {max_guess - i-1} attempts left")
            
        
        else:
            print(f"Too Low. {max_guess - i-1} attempts left")
            
    print(f"Out of Guesses. The number was {RandomNumber}")

def main():
    guess_the_number()

if __name__ == "__main__":
    main()


    