from card import Card
from player import CardList, Player


def test_hand_str():
	player = Player("P1")
	player.hand.extend(CardList([Card("K", "S"), Card("7", "H"), Card("A", "D")]))
	assert player.hand_str() == "[KS, 7H, AD]"


def test_hand_str_redacted():
	player = Player("P2")
	player.hand.extend(CardList([Card("K", "S"), Card("7", "H"), Card("A", "D")]))
	assert player.hand_str(True) == "[**, **, **]"


def test_hand_str_indexed():
	player = Player("P3")
	player.hand.extend(CardList([Card("K", "S"), Card("7", "H"), Card("A", "D")]))
	assert player.hand_str_indexed() == "0: KS,  1: 7H,  2: AD"

def test_calc_hand_points():
	player1 = Player("numbers")
	player1.hand.extend(CardList([Card("2", "S")]))
	assert player1.calculate_hand_points() == 5
	
	player2 = Player("face")
	player2.hand.extend(CardList([Card("K", "H")]))
	assert player2.calculate_hand_points() == 10
	
	player3 = Player("ace")
	player3.hand.extend(CardList([Card("A", "D")]))
	assert player3.calculate_hand_points() == 15

	player4 = Player("joker")
	player4.hand.extend(CardList([Card("Joker")]))
	assert player4.calculate_hand_points() == 25


	player5 = Player("small hand")
	player5.hand.extend(CardList([Card("2", "S"), Card("K", "H"), Card("A", "D"), Card("Joker")]))
	assert player5.calculate_hand_points() == 55

	player6 = Player("all cards")
	player6.hand.extend(CardList([Card("2", "S"), Card("3", "H"), Card("4", "D"), Card("5", "S"), Card("6", "H"), Card("7", "D"), Card("8", "S"), Card("9", "H"), Card("10", "D"), Card("J", "S"), Card("Q", "H"), Card("K", "D"), Card("A", "S"), Card("Joker")]))
	assert player6.calculate_hand_points() == 120
