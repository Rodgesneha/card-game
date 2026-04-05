class Round:
    def resolve_round(self, cards):
        raise NotImplementedError("Subclasses must implement resolve_round()")


class HighCardRound(Round):

    def resolve_round(self, cards):
        if cards[0] > cards[1]:
            winner = 0
        elif cards[0] < cards[1]:
            winner = 1
        else:
            winner = -1
        return winner


class LowCardRound(Round):

    def resolve_round(self, cards):
        if cards[0] < cards[1]:
            winner = 0
        elif cards[0] > cards[1]:
            winner = 1
        else:
            winner = -1
        return winner