fruits =[
    "Apple", "Banana", "Mango", "Orange",
    "Grapes", "Pineapple", "Papaya", "Strawberry",
    "Blueberry", "Raspberry", "Watermelon", "Muskmelon",
    "Kiwi", "Guava", "Pomegranate", "Cherry",
    "Peach", "Pear", "Plum", "Apricot" ]

def guess_fruit():

    import random
    myfruit = random.choice(fruits).lower()

    guessed_letters = []
    guess = ''
    attempts = len(myfruit) + 2

    while attempts >0:

        display =''.join([c if c in guessed_letters else '_' for c in myfruit])
        print(f"Guess the word {display}")

        if '_' not in display:
            print(f"You guessed correctly. The word is {myfruit}")
            return 

        letter = input("Guess a letter: ").lower()

        if letter in guessed_letters:
            print(f"{letter} already guessed. ")
            continue
        
        guessed_letters.append(letter)


        if letter in myfruit:
            print(f"Good guess")
            
        else:
            attempts -= 1
            print(f"{letter} is not in the word. {attempts} attempts left")
             
    
    print(f"Better luck next time. The word was {myfruit}")


def main():
    guess_fruit()


if __name__ == "__main__":
    main()

