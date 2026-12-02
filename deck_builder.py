# Builds a CardList containing a number of full decks of cards plus a number of Jokers

from typing import Final

from card_list import Card, CardList


def deck_builder(num_decks: int = 1, num_jokers = 2) -> CardList:
	deck = CardList()
	for i in range(num_decks):
		deck.extend(_generate_deck())
	for i in range(num_jokers):
		deck.append(Card("Joker"))
	return deck

STANDARD_SUITS: Final[list[str]] = ["C", "H", "S", "D"]
STANDARD_RANKS: Final[list[str]] = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
def _generate_deck() -> CardList:
	deck = CardList()
	for suit in STANDARD_SUITS:
		for rank in STANDARD_RANKS:
			deck.append(Card(rank, suit))
	return deck
