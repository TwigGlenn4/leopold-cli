# A CardList is a list of Card items
# Inherits from UserList so all list methods are available including append(), pop(), copy()
# Can be sorted by rank then suit, or by suit then rank
# Can be shuffled into a random order
# Can be re-ordered by moving an index to a new index which leaves other cards in order

import random
from collections import UserList
from copy import copy

from card import Card


class CardList(UserList[Card]):
	"""An ordered list of Cards"""

	def sort_rank(self, reverse: bool = False):
		self.data.sort(reverse=reverse, key=Card.sort_rank_key)

	def sort_suit(self, reverse: bool = False):
		self.data.sort(reverse=reverse, key=Card.sort_suit_key)

	def shuffle(self, seed: int | None = None):
		"""Shuffle the deck into a random order."""
		random.seed(seed)
		random.shuffle(self.data)

	def move_card(self, src_idx: int, dest_idx: int):
		"""Moves a card from src_ids to just before dest_idx in the original list."""

		if src_idx == dest_idx: # do nothing if indexes match
			return

		if src_idx < 0 or dest_idx < 0:
			raise IndexError("move_card() does not support negative indices")

		# copy card into dest
		self.data.insert(dest_idx, self.data[src_idx])
		# adjust src_idx to track card if inserted before source
		if dest_idx < src_idx: 
			src_idx += 1
		# remove old card
		self.data.pop(src_idx)

	def peek(self) -> Card:
		"""Get a copy of the card at the end of the deck."""
		return copy(self.data[-1])

	def pop_end(self) -> Card:
		"""Pop the card at the end of the deck."""
		return self.data.pop(-1)


	def __str__(self):
		items = ", ".join(str(item) for item in self.data)
		return f"[{items}]"

	def str(self, redacted: bool = False) -> str:
		if redacted:
			blanks: list[str] = []
			for i in range(len(self.data)):
				blanks.append("**")
			items = ", ".join(blanks)
			return f"[{items}]"
		else:
			return str(self)
	
	def str_indexed(self) -> str:
		indexed_cards: list[str] = []
		for index, card in enumerate(self.data):
			indexed_cards.append(f"{index}: {card}")
		return ",  ".join(indexed_cards)
