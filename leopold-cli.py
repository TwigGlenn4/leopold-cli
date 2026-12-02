
from typing import Final

from deck_builder import Card, CardList, deck_builder


def prompt_limited_options(prompt: str, options: list[str]) -> str:
	response: str = ""
	while True:
		response = input(prompt).strip()
		if response.lower() in options:
			break
		print("Invalid option.")
	return response



def prompt_player_count() -> int:
	num_players: int = 0
	while num_players <= 1:
		try:
			num_players = int(input("Enter number of players: "))
		except ValueError:
			print("Please enter an integer number of players greater than 1")
	return num_players

class Leopold:

	NUM_CARDS_IN_DEAL: int = 10
	MAX_CARDS_IN_HAND: int = 20
	GAME_STAGES: Final[list[list[int]]] = [[3, 3], [3, 4], [4, 4], [3, 3, 3], [3, 3, 4], [3, 4, 4], [4, 4, 4]]

	def __init__(self, num_players: int, seed: int | None):
		self.num_players: int = num_players
		self.seed: int | None = seed

		self.deck: CardList = deck_builder(2, 2)
		"""Always pop from the end of the deck. `pop(-1)`"""
		self.discard: CardList = CardList()
		"""Append or pop from the end of the deck."""
		self.player_hands: list[CardList] = []
		for player in range(self.num_players):
			self.player_hands.append(CardList())

		self.current_stage: int = 0
		self.current_player_turn: int = 0

		self.round_winner: int = -1

	def start_round(self) -> None:
		self.deck.shuffle(self.seed)
		self.deal_hands()
		self.discard.append(self.deck.pop_end())
		self.print_game_state("GAME STATE", False)
		self.round_loop()

	def round_loop(self) -> None:
		while self.round_winner < 0:
			self.run_player_turn()
			self.current_player_turn = (self.current_player_turn + 1) % self.num_players
			# reshuffle the discard pile into bottom of deck when deck is empty.
			if len(self.deck) < 1:
				print("Reshuffling discard onto the bottom of the deck...")
				discard_top: Card = self.discard.pop_end()
				self.discard.shuffle()
				self.discard.extend(self.deck)
				self.deck = self.discard.copy()
				self.discard.clear()
				self.discard.append(discard_top)
			self.print_game_state("GAME STATE", False)
		print(f"Player {self.round_winner} won the round!")

	def deal_hands(self) -> None:
		for hand in self.player_hands:
			for i in range(self.NUM_CARDS_IN_DEAL):
				hand.append(self.deck.pop_end())
			hand.sort_rank()
		
	def game_stage_string(self) -> str:
		if self.current_stage < 0 or self.current_stage > len(Leopold.GAME_STAGES):
			raise ValueError("stage out of bounds")
		card_sum: int = 0
		group_names: list[str] = []
		for value in Leopold.GAME_STAGES[self.current_stage]:
			card_sum += value
			match value:
				case 3:
					group_names.append("3 set")
				case 4:
					group_names.append("4 straight")
		return f"Stage {card_sum} - {", ".join(group_names)}"

	def print_game_state(self, header: str, redact_other_player_hands: bool = True) -> None:
		print("\n-----------------------------------------------------------------------")
		print(header)
		print(f"Cards in deck: {len(self.deck):03d}\t Top card on discard: {self.discard.peek()}\t Play out: {self.game_stage_string()}")
		for player_num in range(self.num_players):
			is_active: str = " "
			hand: str = str(self.player_hands[player_num])
			if player_num == self.current_player_turn:
				is_active = "-"
			elif redact_other_player_hands:
				hand = self._redacted_cardlist_str(len(self.player_hands[player_num]))
			print(f"{is_active} Player {player_num}'s hand: {hand}")

	@staticmethod
	def _redacted_cardlist_str(length: int = 1) -> str:
		blanks: list[str] = []
		for i in range(length):
			blanks.append("**")
		items = ", ".join(blanks)
		return f"[{items}]"

	@staticmethod
	def _indexed_cardlist_str(list: CardList) -> str:
		indexed_cards: list[str] = []
		for index, card in enumerate(list):
			indexed_cards.append(f"{index}: {card}")
		return ",  ".join(indexed_cards)

	def run_player_turn(self) -> None:
		self.print_game_state(f"Player {self.current_player_turn}'s turn", True)
		self._player_turn_draw()

		while True:
			print(f"Your hand: {self.player_hands[self.current_player_turn]}")
			play_response = prompt_limited_options("Play your turn.\n  1: Rearrange your hand\n  2: Play out\n  3: End turn and discard a card\n", ["1", "2", "3"])
			match play_response:
				case "1":
					self._player_turn_rearrange_hand()
				case "2":
					print("Not Implemented Yet")
				case "3":
					self._player_turn_end()
					break

	def _player_turn_draw(self) -> None:
		draw_response = prompt_limited_options(f"Draw a card.\n  1: Draw random card from deck\n  2: Draw {self.discard.peek()} from discard\n", ["1", "2"])
		match draw_response:
			case "1":
				self.player_hands[self.current_player_turn].append(self.deck.pop_end())
				print(f"Drew a {self.player_hands[self.current_player_turn].peek()} from the deck...")
			case "2":
				self.player_hands[self.current_player_turn].append(self.discard.pop_end())
				print(f"Drew a {self.player_hands[self.current_player_turn].peek()} from discard...")
			case _:
				raise ValueError("Got invalid value from draw_response")

	def _player_turn_rearrange_hand(self) -> None:
		print("Rearranging your hand.")
		while True:
			print(f"Your hand: {self._indexed_cardlist_str(self.player_hands[self.current_player_turn])}")
			print("Commands:        done        sort rank        sort suit        move [card_index] [destination_index]")
			command: list[str] = input("Command: ").strip().lower().split(maxsplit=3)
			match command[0]:
				case "done":
					break
				case "sort":
					match command[1]:
						case "rank":
							self.player_hands[self.current_player_turn].sort_rank()
						case "suit":
							self.player_hands[self.current_player_turn].sort_suit()
						case _:
							print("sort: invalid argument")
				case "move":
					if len(command) < 3 or len(command) > 3:
						print("move: invalid argument count")
						continue
					try:
						src_idx = int(command[1])
						dest_idx = int(command[2])
						if src_idx < 0 or src_idx > len(self.player_hands[self.current_player_turn]):
							print("move: invalid card_index.")
							continue
						if dest_idx < 0 or dest_idx > len(self.player_hands[self.current_player_turn]):
							print("move: invalid destination_index.")
							continue
						self.player_hands[self.current_player_turn].move_card(src_idx, dest_idx)
					except ValueError:
						print("move: invalid argument: must be an integer.")
				case _:
					print("Invalid command.")

	def _player_turn_end(self) -> None:
		print("Ending turn, pick a card to discard")
		discard_index: int = -1
		# items = ", ".join(str(item) for item in self.data)
		# return f"[{items}]"

		indexed_card_string: str = self._indexed_cardlist_str(self.player_hands[self.current_player_turn])

		while True:
			# list cards with index
			print(indexed_card_string)
			# prompt for card index to discard
			try:
				discard_index = int(input("Pick a card to discard: "))
			except ValueError:
				print("Invalid index.")
				continue
			if discard_index > 0 and discard_index < len(self.player_hands[self.current_player_turn]):
				break
			print("Invalid index.")
		
		# pop card and append to discard stack
		self.discard.append(self.player_hands[self.current_player_turn].pop(discard_index))

				



def main():
	try:
		num_players = prompt_player_count()
		game = Leopold(num_players, 0)
		game.start_round()
	except KeyboardInterrupt:
		print("\nAborted...")

if __name__ == "__main__":
	main()
