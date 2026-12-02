from copy import copy

from card import Card


def test_name():
	assert Card("2", "H").name() == "2H" # two of hears
	assert Card("J", "D").name() == "JD" # jack of diamonds

def test_str():
	assert str(Card("A", "C")) == "AC" # ace of clubs
	assert str(Card("Joker")) == "Joker" # joker

def test_repr():
	assert repr(Card("A", "C")) == 'Card("A", "C")'
	assert repr(Card("Joker")) == 'Card("Joker")' # joker

def test_value():
	assert Card("2", "H").value() == 2
	assert Card("10", "H").value() == 10
	assert Card("J", "H").value() == 11
	assert Card("Q", "H").value() == 12
	assert Card("K", "H").value() == 13
	assert Card("A", "H").value() == 14
	assert Card("Joker").value() == 15

def test_lt():
	assert Card("2", "H") < Card("3", "H") # numerical, same suit
	assert Card("2", "H") < Card("3", "D") # numerical, diff suit
	assert Card("9", "H") < Card("J", "D") # num < J
	assert Card("9", "H") < Card("Q", "D") # num < Q
	assert Card("9", "H") < Card("K", "D") # num < K
	assert Card("K", "H") < Card("A", "D") # K < A
	assert Card("A", "H") < Card("Joker") # A < Joker

def test_eq():
	assert Card("2", "H") != Card("3", "D") # complete mismatch
	assert Card("2", "H") != Card("3", "H") # suit match
	assert Card("9", "H") != Card("9", "D") # rank match
	assert Card("6", "S") == Card("6", "S") # exact match
	assert Card("Joker") == Card("Joker") # joker match

def test_copy():
	c1 = Card("4", "D")
	c2 = copy(c1)
	assert not c1 is c2 # verify they aren't the same object
	c1.suit = "H"
	assert c2.suit == "D" # verfy changes to c1 do not apply to c2

def test_sort_rank_key():
	# SUIT_ORDER = {"C":1, "H":2, "S":3, "D":4}
	assert Card("2", "H").sort_rank_key() == (2, 2)
	assert Card("10", "H").sort_rank_key() == (10, 2)
	assert Card("J", "C").sort_rank_key() == (11, 1)
	assert Card("Q", "S").sort_rank_key() == (12, 3)
	assert Card("K", "S").sort_rank_key() == (13, 3)
	assert Card("A", "D").sort_rank_key() == (14, 4)
	assert Card("Joker").sort_rank_key() == (15, 5)

def test_sort_suit_key():
	# SUIT_ORDER = {"C":1, "H":2, "S":3, "D":4}
	assert Card("2", "H").sort_suit_key() == (2, 2)
	assert Card("10", "H").sort_suit_key() == (2, 10)
	assert Card("J", "C").sort_suit_key() == (1, 11)
	assert Card("Q", "S").sort_suit_key() == (3, 12)
	assert Card("K", "S").sort_suit_key() == (3, 13)
	assert Card("A", "D").sort_suit_key() == (4, 14)
	assert Card("Joker").sort_suit_key() == (5, 15)
