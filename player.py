# A Player keeps its own hand of cards in a CardList and contains extra data for gamestate management


from card_list import Card, CardList


class Player:
	"""A player in leopold"""

	def __init__(self, name:str):
		self.hand: CardList = CardList()
		"""Cards available to play with."""
		self.playout_cards: list[CardList] = []
		"""A list of CardLists representing the stacks that were played out. Empty list has not yet played out."""
		self.name: str = name
		self.points: int = 0

	def rearrange_hand(self) -> None:
		print("Rearranging your hand.")
		while True:
			print(f"Your hand: {self.hand.str_indexed()}")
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
		return len(self.playout_cards) > 0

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

	def play_out(self, stage: list[int]) -> bool:
		"""Attempt to play out by having the player arrange the cards. Return: `False`: Attempt aborted or impossible, `True`: Successfully played out."""
		cards_required: int = sum(stage)
		if cards_required > len(self.hand):
			print(f"You don't have enough cards to play out. You have {len(self.hand)} of {cards_required} needed.")
			return False

		# playout_cards should be empty at this point.
		assert(len(self.playout_cards)) == 0

		for _ in stage:
			self.playout_cards.append(CardList())

		print("Playing out...")
		while True:

			print(self.playout_cards_str(multiline_indent=2, stage=stage))
			play_index: int = -1
			while True:
				print(self.hand.str_indexed())
				index_response = input("Select card to play (e to exit): ")
				if index_response == "e":
					self.play_out_abort()
					return False
				try:
					play_index = int(index_response)
				except ValueError:
					print("Not a numerical card index.")
					continue
				if play_index < 0 or play_index > len(self.hand):
					print("Index out of bounds.")
					continue
				break
			target_stack: int = -1
			while True:
				print(f"Playing out {self.hand[play_index]}")
				print(self.playout_cards_str(multiline_indent=2, stage=stage))
				target_response = input("Select stack to play onto (e to exit): ")
				if target_response == "e":
					self.play_out_abort()
					return False
				try:
					target_stack = int(target_response)
				except ValueError:
					print("Not a number.")
					continue
				if target_stack < 0 or target_stack > len(self.playout_cards):
					print("Index out of bounds.")
					continue
				break
			card_in_play: Card = self.hand.pop(play_index)
			# check if card_in_play can go into target_stack
			self.playout_cards[target_stack].append(card_in_play)

			all_stacks_valid: bool = True
			for i, type in enumerate(stage):
				if type == 3:
					if not validate_playout_stack(self.playout_cards[i], False):
						all_stacks_valid = False
						break
				elif type == 4:
					if not validate_playout_stack(self.playout_cards[i], True):
						all_stacks_valid = False
						break
				else:
					raise ValueError("Invalid contents in stage")
			if all_stacks_valid:
				print("Valid playout formed!")
				return True


	def play_out_abort(self) -> None:
		for stack in self.playout_cards:
			self.hand.extend(stack)
			stack.clear()
		self.playout_cards.clear()

	def playout_cards_str(self, multiline_indent: int | None = None, stage: list[int] | None = None) -> str:
		output: str = ""
		if multiline_indent:
			for i, stack in enumerate(self.playout_cards):
				type = "Stack"
				if stage and stage[i]:
					match stage[i]:
						case 3:
							type = "Set"
						case 4:
							type = "Straight"
						case _:
							raise ValueError("Invalid stage content, expected list of 3's and 4's.")
				output += f"{" " * multiline_indent}{type} {i}: {stack.str_indexed()}\n"
			output = output[:-1]
		else:
			for stack in self.playout_cards:
				output += str(stack) + "  "
		return output

def validate_playout_stack(stack: CardList, is_straight:bool) -> bool:
	num_cards: int = len(stack)
	if not is_straight:
		# set
		if num_cards < 3:
			return False
		non_joker_ranks: set[str] = set()
		for card in stack:
			if card.rank != "Joker":
				non_joker_ranks.add(card.rank)
		return len(non_joker_ranks) == 1
	else:
		# straight
		# NOTE: The following logic for detecting a straight was mostly vibe-coded.
		if num_cards < 4 or num_cards > 14:
			return False
		non_jokers: list[tuple[int, Card]] = []
		for idx, card in enumerate(stack):
			if card.rank != "Joker":
				non_jokers.append((idx, card))
		# check suit match
		suit_list: set[str] = {card.suit for _, card in non_jokers}
		if len(suit_list) > 1:
			return False
		# check aces
		ace_indices: list[int] = []
		for i, card in enumerate(stack):
			if card.rank == "A":
				ace_indices.append(i)
		if (len(ace_indices) == 1 and ace_indices[0] not in (0, num_cards-1) or # if single ace isn't at an end, it's invalid.
			len(ace_indices) == 2 and ace_indices != [0, num_cards -1] or # if two aces aren't both ends, it's invalid
			len(ace_indices) >= 3): # 3 or more aces are invalid
			return False
		# all jokers is valid
		if not non_jokers:
			return True
		# limit range of start coords
		min_start: int = 1
		max_start: int = 14 - (num_cards - 1)
		if min_start > max_start:
			return False

		possible_starts: set[int] | None = None
		for index, card in non_jokers:
			allowed_values = _straight_card_allowed_values(card, index, num_cards)
			starts_for_card: set[int] = set()
			for value in allowed_values:
				if min_start <= value - index <= max_start:
					starts_for_card.add(value - index)
			if not starts_for_card:
				return False
			if possible_starts is None:
				possible_starts = starts_for_card
			else:
				possible_starts &= starts_for_card
				if not possible_starts:
					return False
		return bool(possible_starts)



def _straight_card_allowed_values(card: Card, index: int, length: int) -> set[int]:
	values: set[int] = set()
	if card.rank == "A":
		if index == 0:
			values.add(1)
		if index == length-1:
			values.add(14)
	elif 2 <= card.value() <= 13:
		values.add(card.value())
	return values

# def can_card_fit_playout_stack(stack: CardList, card: Card, is_straight: bool) -> tuple[bool, int]:
# 	"""Brute-force approach may be easiest..."""
