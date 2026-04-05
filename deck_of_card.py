import random

from card import RANKS, SUITS, Card


class DeckOfCards:
    def __init__(self):
        self.__deck_of_cards = []
        self.create_deck()

    def create_deck(self):
        self.__deck_of_cards = []
        for suit in SUITS:
            for rank in RANKS:
                self.__deck_of_cards.append(Card(rank, suit))
        print(f"Created deck with {len(self.__deck_of_cards)} cards")

    def deal_card(self, num_of_players):
        cards = []
        if len(self.__deck_of_cards) >= num_of_players:
            for _ in range(num_of_players):
                cards.append(self.__deck_of_cards.pop())

        return cards

    def shuffle_cards(self):
        random.shuffle(self.__deck_of_cards)