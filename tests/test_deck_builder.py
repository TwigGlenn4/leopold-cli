from deck_builder import CardList, deck_builder


def test_single_deck():
	deck: CardList = deck_builder()
	deck.sort_suit()
	assert str(deck) == "[2C, 3C, 4C, 5C, 6C, 7C, 8C, 9C, 10C, JC, QC, KC, AC, 2H, 3H, 4H, 5H, 6H, 7H, 8H, 9H, 10H, JH, QH, KH, AH, 2S, 3S, 4S, 5S, 6S, 7S, 8S, 9S, 10S, JS, QS, KS, AS, 2D, 3D, 4D, 5D, 6D, 7D, 8D, 9D, 10D, JD, QD, KD, AD, Joker, Joker]"

def test_single_deck_no_joker():
	deck: CardList = deck_builder(1, 0)
	deck.sort_suit()
	assert str(deck) == "[2C, 3C, 4C, 5C, 6C, 7C, 8C, 9C, 10C, JC, QC, KC, AC, 2H, 3H, 4H, 5H, 6H, 7H, 8H, 9H, 10H, JH, QH, KH, AH, 2S, 3S, 4S, 5S, 6S, 7S, 8S, 9S, 10S, JS, QS, KS, AS, 2D, 3D, 4D, 5D, 6D, 7D, 8D, 9D, 10D, JD, QD, KD, AD]"

def test_double_deck_five_joker():
	deck: CardList = deck_builder(2, 5)
	deck.sort_suit()
	assert str(deck) == "[2C, 2C, 3C, 3C, 4C, 4C, 5C, 5C, 6C, 6C, 7C, 7C, 8C, 8C, 9C, 9C, 10C, 10C, JC, JC, QC, QC, KC, KC, AC, AC, 2H, 2H, 3H, 3H, 4H, 4H, 5H, 5H, 6H, 6H, 7H, 7H, 8H, 8H, 9H, 9H, 10H, 10H, JH, JH, QH, QH, KH, KH, AH, AH, \
2S, 2S, 3S, 3S, 4S, 4S, 5S, 5S, 6S, 6S, 7S, 7S, 8S, 8S, 9S, 9S, 10S, 10S, JS, JS, QS, QS, KS, KS, AS, AS, 2D, 2D, 3D, 3D, 4D, 4D, 5D, 5D, 6D, 6D, 7D, 7D, 8D, 8D, 9D, 9D, 10D, 10D, JD, JD, QD, QD, KD, KD, AD, AD, Joker, Joker, Joker, Joker, Joker]"
