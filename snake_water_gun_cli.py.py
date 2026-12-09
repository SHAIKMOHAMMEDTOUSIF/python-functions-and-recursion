import random

# Function 1 => Game Rules

def show_rules():
    print("\n==============================================")
    print("                  Game Rules                 ")
    print("==============================================")
    print("snake defeats water")
    print("water defeats gun")
    print("gun defeats snake")
    print("same choice results in draw of game ")
    print("\n==============================================")

# function 2 => Get User Choice

choices=["snake","water","gun"]

def get_user_choice():

    while True:
        user_choice=input("\n Enter Your Choice : ").strip().lower()
        if user_choice in choices:
            return user_choice
        print("Invalid Choice! please enter the ur choice from this snake,water and gun")

# function 3 => generating the computer choice

def get_computer_choice():
    choices=["snake","water","gun"]
    computer_choice = random.choice(choices)
    return computer_choice


# function 4 =>  decide the round winner

def finding_winner(user_choice,computer_choice):

    if user_choice == computer_choice:
        return "Draw"

    elif user_choice=="snake" and computer_choice=="water":
        return "user"

    elif user_choice=="water" and computer_choice=="gun":
        return "user"

    elif user_choice=="gun" and computer_choice=="snake":
        return "user"

    else:
        return "computer"


# function 5 Round result

def display_round_results(user_choice,computer_choice,winner):

    print("\n----------------------------------------------")
    print("                 ROUND RESULT")
    print("----------------------------------------------")

    print("user_choice          :",user_choice)
    print("computer_choice          :",computer_choice)

    if winner=="user":
        print("Result       :,you won this round")

    elif winner=="computer":
        print("Result       :,computer won this round")
    else:
        print("Result       :, this round is draw")


# function 6 => displaying the final score

def display_final_score(user_score,computer_score,draw_score):

    print("\n==============================================")
    print("                FINAL SCORE")
    print("==============================================")

    print("user score   :",user_score)
    print("computer score   :",computer_score)
    print("draws    :",draw_score)


    if user_score > computer_score:
        print("\n FINAL WINNER IS : YOU!")
    elif computer_score > user_score:
        print("\n💻 FINAL WINNER IS : COMPUTER!")
    else:
        print("\n FINAL RESULT: MATCH DRAW!")



# main game function

def play():

    show_rules()

    rounds=int(input("\nenter the rounds how many you want to play :"))

    user_score=0
    computer_score=0
    draw_score=0

    for number_of_rounds in range(1,rounds+1):

        print("\n==============================================")
        print("                 ROUND", number_of_rounds)
        print("==============================================")

        user_choice=get_user_choice()
        computer_choice=get_computer_choice()
        winner=finding_winner(user_choice,computer_choice)

        if winner == "user":
            user_score += 1
        elif winner == "computer":
            computer_score += 1
        else:
            draw_score += 1


            display_round_results(
                user_choice,
                computer_choice,
                winner
            )

            print("\nCurrent Score:")
        print("You       :", user_score)
        print("Computer  :", computer_score)
        print("Draws     :", draw_score)


        display_final_score(
        user_score,
        computer_score,
        draw_score
    )
        
print("\n==============================================")
print("       WELCOME TO SNAKE WATER GUN")
print("==============================================")


play()