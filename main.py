import sys

from deck_of_card import DeckOfCards
from rounds import HighCardRound, LowCardRound


def get_int_input(prompt, valid_choices=None):
    while True:
        user_input = input(prompt)
        try:
            value = int(user_input)
        except ValueError:
            print(f"Invalid input received for numeric prompt: {user_input}")
            continue

        if valid_choices is not None and value not in valid_choices:
            print(f"Invalid menu choice selected: {value}")
            continue

        return value


def main():
    print("=========== Starting card game ===========")

    while True:
        print("\nChoose the type of round")
        print("\t1 : High Round")
        print("\t2 : Low Round")
        print("\t3 : Exit")
        choice = get_int_input("Enter your choice : ", valid_choices=[1, 2, 3])

        if choice == 3:
            print("Exiting application on user request")
            sys.exit()

        if choice == 1:
            start_round(True)
        elif choice == 2:
            start_round(False)


def start_round(is_high_round):
    current_round = HighCardRound() if is_high_round else LowCardRound()
    round_type = "HighCardRound" if is_high_round else "LowCardRound"

    print(f"\n=========== Starting new {round_type} ===========")
    scores = [0, 0]

    deck = DeckOfCards()
    deck.shuffle_cards()
    choice = 1

    while True:
        if choice == 1:
            print("\nDealing cards for a new hand")
            cards = deck.deal_card(2)

            if not cards:
                print("Not enough cards to deal another hand")
                break
            
            print(f"Player1 : {cards[0]}\nPlayer2 : {cards[1]}")

            winner = current_round.resolve_round(cards)

            if winner == -1:
                print("Round resulted in a tie")
            else:
                scores[winner] += 1
                print(f"Round winner is Player{winner + 1}; updated scores {scores}")

        elif choice == 2:
            print("User requested to start a new game")
            break

        elif choice == 3:
            print("User requested to exit during the current round")
            sys.exit()

        else:
            print(f"Invalid in-round menu choice: {choice}")

        print("\n\t1. Continue")
        print("\t2. Start new game")
        print("\t3. Exit")
        choice = get_int_input("Enter choice : ", valid_choices=[1, 2, 3])

    final_winner = -1
    tie = False
    if scores[0] > scores[1]:
        final_winner = 1
    elif scores[0] < scores[1]:
        final_winner = 2
    else:
        tie = True

    if tie:
        print(f"The game ended in a tie with scores {scores}")
    else:
        print(f"Final winner is Player{final_winner} with scores {scores}")



main()
