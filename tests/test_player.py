from card import Card
from player import CardList, Player, validate_playout_stack


def test_hand_str():
	player = Player("P1")
	player.hand.extend(CardList([Card("K", "S"), Card("7", "H"), Card("A", "D")]))
	assert player.hand.str() == "[KS, 7H, AD]"


def test_hand_str_redacted():
	player = Player("P2")
	player.hand.extend(CardList([Card("K", "S"), Card("7", "H"), Card("A", "D")]))
	assert player.hand.str(True) == "[**, **, **]"


def test_hand_str_indexed():
	player = Player("P3")
	player.hand.extend(CardList([Card("K", "S"), Card("7", "H"), Card("A", "D")]))
	assert player.hand.str_indexed() == "0: KS,  1: 7H,  2: AD"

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


def test_validate_playout_set():
	# True: 3S, 3D, 3H
	assert validate_playout_stack(CardList([Card("3", "S"), Card("3", "D"), Card("3", "H")]), is_straight=False) == True
	# True: 3S, 3D, 3H, 3C
	assert validate_playout_stack(CardList([Card("3", "S"), Card("3", "D"), Card("3", "H"), Card("3", "C")]), is_straight=False) == True
	# True: 3S, Joker, 3H
	assert validate_playout_stack(CardList([Card("3", "S"), Card("Joker"), Card("3", "H")]), is_straight=False) == True
	# True: Joker, 3S, 3H
	assert validate_playout_stack(CardList([Card("Joker"), Card("3", "S"), Card("3", "H")]), is_straight=False) == True
	# False: Joker, 3S, 2H
	assert validate_playout_stack(CardList([Card("Joker"), Card("3", "S"), Card("2", "H")]), is_straight=False) == False


def test_validate_playout_straight():
	# True: 4S, 5S, Joker, 7S
	assert validate_playout_stack(CardList([Card("4", "S"), Card("5", "S"), Card("Joker"), Card("7", "S")]), is_straight=True) == True

	# True: AH, 2H, 3H, 4H, 5H, 6H, 7H, 8H, 9H, 10H, JH, QH, KH, AH
	full_heart_straight = CardList([Card("A", "H"), Card("2", "H"), Card("3", "H"), Card("4", "H"), Card("5", "H"), Card("6", "H"), Card("7", "H"), Card("8", "H"), Card("9", "H"), Card("10", "H"), Card("J", "H"), Card("Q", "H"), Card("K", "H"), Card("A", "H")])
	assert validate_playout_stack(full_heart_straight, is_straight=True) == True

	# False: KD, AD, 2D, 3D
	assert validate_playout_stack(CardList([Card("K", "D"), Card("A", "D"), Card("2", "D"), Card("3", "D")]), is_straight=True) == False

	# True: Joker, Joker, Joker, Joker, Joker
	assert validate_playout_stack(CardList([Card("Joker"), Card("Joker"), Card("Joker"), Card("Joker"), Card("Joker")]), is_straight=True) == True
