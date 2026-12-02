# A Card is defined by it's suit and value, with the exception of jokers which may take the place of any other single card that the player wishes.
# Every card has a value determined by its rank. Note that Aces (Card.VALUE_ACE) and Jokers (Card.VALUE_JOKER) usually need special handling, and therefore have constants assigned to their value.

from typing import Final, Self


class Card:
	"""A Card is defined by a rank and suit. A Joker is a special card with no suit.
	Comparison: Cards compare by rank, the less-than operator < is defined."""
	RANK_VALUE: Final[dict[str, int]] = {"2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, "9":9, "10":10, "J":11, "Q":12, "K":13, "A":14, "Joker":15}
	SUIT_ORDER: Final[dict[str, int]] = {"C":1, "H":2, "S":3, "D":4, "Joker":5}

	def __init__(self, card_rank:str, card_suit:str|None = None):
		"""`card_rank`: the rank of a card: 2-10, J, Q, K, A, Joker)\n
		`card_suit`: H, D, C, S, Joker"""

		if card_rank not in self.RANK_VALUE:
			raise ValueError(f"Invalid rank {card_rank}")
		
		if card_rank == "Joker": # if joker rank is used, force joker suit
			card_suit = "Joker"

		if card_suit not in self.SUIT_ORDER:
			raise ValueError(f"Invalid rank {card_suit}")
		
		self.rank = card_rank
		self.suit = card_suit

	def name(self) -> str:
		if self.rank == "Joker":
			return "Joker"
		return f"{self.rank}{self.suit}"
	
	def __str__(self) -> str:
		return self.name()

	def __repr__(self) -> str:
		suit = f', "{self.suit}"'
		if self.suit == "Joker":
			suit = ""
		return f'Card("{self.rank}"{suit})'

	def __lt__(self, other:Self) -> bool:
		"""Strictly rank-based. True if rank of self < rank of other. K < A < Joker."""
		return self.value() < other.value()

	def __eq__(self, other:Self) -> bool:
		"""Rank and Suit equality"""
		return self.suit == other.suit and self.rank == other.rank

	def __copy__(self) -> Self:
		return type(self)(self.rank, self.suit)
	
	def value(self) -> int:
		"""Gets the value of a card's rank. Note: always treats Ace as high with value 14.\n
		Typically needs special handling for values `14` (Ace) and `15`(Joker) ."""
		return Card.RANK_VALUE[self.rank]
		
	def sort_rank_key(self):
		return (self.value(), Card.SUIT_ORDER[self.suit])

	def sort_suit_key(self):
		return (Card.SUIT_ORDER[self.suit], self.value())
