# A Player keeps its own hand of cards in a CardList and contains extra data for gamestate management


from card_list import CardList


class Player:
	"""A player in leopold"""

	def __init__(self, name:str):
		self.hand: CardList = CardList()
		"""Cards available to play with."""
		self.playout_cards: list[CardList] = []
		"""A list of CardLists representing the stacks that were played out. Empty list has not yet plaid out."""
		self.name: str = name
		self.points: int = 0

	def hand_str(self, redacted: bool = False) -> str:
		if redacted:
			blanks: list[str] = []
			for i in range(len(self.hand)):
				blanks.append("**")
			items = ", ".join(blanks)
			return f"[{items}]"
		else:
			return str(self.hand)

	def hand_str_indexed(self) -> str:
		indexed_cards: list[str] = []
		for index, card in enumerate(self.hand):
			indexed_cards.append(f"{index}: {card}")
		return ",  ".join(indexed_cards)

	def rearrange_hand(self) -> None:
		print("Rearranging your hand.")
		while True:
			print(f"Your hand: {self.hand_str_indexed()}")
			print("Commands:        done        sort rank        sort suit        move [card_index] [destination_index]")
			command: list[str] = input("Command: ").strip().lower().split(maxsplit=3)
			match command[0]:
				case "done":
					break
				case "sort":
					match command[1]:
						case "rank":
							self.hand.sort_rank()
						case "suit":
							self.hand.sort_suit()
						case _:
							print("sort: invalid argument")
				case "move":
					if len(command) < 3 or len(command) > 3:
						print("move: invalid argument count")
						continue
					try:
						src_idx = int(command[1])
						dest_idx = int(command[2])
						if src_idx < 0 or src_idx > len(self.hand):
							print("move: invalid card_index.")
							continue
						if dest_idx < 0 or dest_idx > len(self.hand):
							print("move: invalid destination_index.")
							continue
						self.hand.move_card(src_idx, dest_idx)
					except ValueError:
						print("move: invalid argument: must be an integer.")
				case _:
					print("Invalid command.")

	def has_played_out(self):
		return len(self.playout_cards) <= 0

	def __str__(self):
		return f"Player {self.name}"

	def calculate_hand_points(self) -> int:
		"""Calculates points in the player's hand and returns the number. Does not clear the deck or add to the player's points directly."""
		points_added: int = 0
		for card in self.hand:
			match card.rank:
				case "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9":
					points_added += 5
				case "10" | "J" | "Q" | "K":
					points_added += 10
				case "A":
					points_added += 15
				case "Joker":
					points_added += 25
				case _:
					raise KeyError(f"Invalid card rank in points calculation: {card.rank} not recognised")
		return points_added

	