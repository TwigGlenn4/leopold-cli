from card_list import Card, CardList


def test_cardlist_append():
	cards = CardList()
	cards.append(Card("7", "H"))
	cards.append(Card("A", "D"))
	assert cards.pop().name() == "AD"
	assert cards.pop().name() == "7H"

def test_cardlist_extend():
	cards = CardList()
	cards.extend([Card("7", "H"), Card("A", "D")])
	assert cards.pop().name() == "AD"
	assert cards.pop().name() == "7H"

def test_cardlist_str():
	cards = CardList([Card("7", "H"), Card("A", "D"), Card("K", "S"), Card("Joker"), Card("J", "C"), Card("Q", "H")])
	assert str(cards) == "[7H, AD, KS, Joker, JC, QH]"

def test_cardlist_sort_rank():
	cards = CardList([Card("7", "H"), Card("A", "D"), Card("K", "S"), Card("Joker"), Card("J", "C"), Card("Q", "H")])
	# pure rank sorting
	assert str(cards) == "[7H, AD, KS, Joker, JC, QH]"
	cards.sort_rank()
	assert str(cards) == "[7H, JC, QH, KS, AD, Joker]"

	# rank and suit sorting
	# SUIT_ORDER = {"C":1, "H":2, "S":3, "D":4}
	cards.extend([Card("K", "H"), Card("K", "D"), Card("K", "C")])
	assert str(cards) == "[7H, JC, QH, KS, AD, Joker, KH, KD, KC]"
	cards.sort_rank()
	assert str(cards) == "[7H, JC, QH, KC, KH, KS, KD, AD, Joker]"


def test_cardlist_sort_suit():
	# SUIT_ORDER = {"C":1, "H":2, "S":3, "D":4}
	cards = CardList([Card("K", "S"), Card("7", "H"), Card("A", "D"), Card("Joker"), Card("J", "C")])
	# pure suit sorting
	assert str(cards) == "[KS, 7H, AD, Joker, JC]"
	cards.sort_suit()
	assert str(cards) == "[JC, 7H, KS, AD, Joker]"

	# suit and rank sorting
	cards.extend([Card("2", "H"), Card("K", "H"), Card("J", "H")])
	assert str(cards) == "[JC, 7H, KS, AD, Joker, 2H, KH, JH]"
	cards.sort_suit()
	assert str(cards) == "[JC, 2H, 7H, JH, KH, KS, AD, Joker]"

def test_sort_duplicates():
	cards = CardList([Card("K", "S"), Card("J", "C"), Card("7", "S"), Card("A", "D"), Card("Joker"), Card("J", "C"), Card("2", "H"), Card("Q", "H"), Card("K", "C")])
	assert str(cards) == "[KS, JC, 7S, AD, Joker, JC, 2H, QH, KC]"
	cards.sort_rank()
	assert str(cards) == "[2H, 7S, JC, JC, QH, KC, KS, AD, Joker]"
	cards.sort_suit()
	assert str(cards) == "[JC, JC, KC, 2H, QH, 7S, KS, AD, Joker]"

def test_shuffle():
	cards = CardList([Card("K", "S"), Card("7", "H"), Card("A", "D"), Card("Joker"), Card("J", "C"), Card("2", "H"), Card("K", "H"), Card("J", "H")])
	assert str(cards) == "[KS, 7H, AD, Joker, JC, 2H, KH, JH]"
	cards.shuffle()
	first_shuffle = str(cards) != "[KS, 7H, AD, Joker, JC, 2H, KH, JH]"
	# two shuffles to reduce chance of getting the same result
	cards.shuffle()
	second_shuffle = str(cards) != "[KS, 7H, AD, Joker, JC, 2H, KH, JH]"
	assert first_shuffle and second_shuffle

def test_move_card():
	cards = CardList([Card("K", "S"), Card("7", "H"), Card("A", "D"), Card("Joker"), Card("J", "C")])
	assert str(cards) == "[KS, 7H, AD, Joker, JC]"
	# move 7H to index 4
	cards.move_card(1, 4)
	assert str(cards) == "[KS, AD, Joker, 7H, JC]"
	# move KS to end (index 5)
	cards.move_card(0, 5)
	assert str(cards) == "[AD, Joker, 7H, JC, KS]"
	# move JC to start (index 0)
	cards.move_card(3, 0)
	assert str(cards) == "[JC, AD, Joker, 7H, KS]"


def test_peek():
	cards = CardList([Card("K", "S"), Card("7", "H"), Card("A", "D"), Card("Joker"), Card("J", "C")])
	end_card = cards.peek()
	assert end_card.name() == "JC" # check peeked card
	end_card.suit = "H"
	assert str(cards) == "[KS, 7H, AD, Joker, JC]" # check that cardlist was not altered by changing peeked copy
	
def test_pop():
	cards = CardList([Card("K", "S"), Card("7", "H"), Card("A", "D"), Card("Joker"), Card("J", "C")])
	assert cards.pop().name() == "JC"
	assert str(cards) == "[KS, 7H, AD, Joker]"
	
