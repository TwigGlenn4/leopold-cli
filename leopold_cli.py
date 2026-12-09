
from typing import Final

from deck_builder import Card, CardList, deck_builder
from player import Player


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
	MAX_CARDS_IN_HAND: int = 18
	GAME_STAGES: Final[list[list[int]]] = [[3, 3], [3, 4], [4, 4], [3, 3, 3], [3, 3, 4], [3, 4, 4], [4, 4, 4]]

	def __init__(self, num_players: int, seed: int | None):
		self.num_players: int = num_players
		self.seed: int | None = seed

		self.deck: CardList = deck_builder(2, 2)
		"""Always pop from the end of the deck. `pop(-1)`"""
		self.discard: CardList = CardList()
		"""Append or pop from the end of the deck."""

		self.players: list[Player] = []
		for player_num in range(self.num_players):
			self.players.append(Player(f"Player{player_num}"))
		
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
			current_player: Player = self.players[self.current_player_turn]
			self.run_player_turn(current_player)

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
		print(f"Player {self.players[self.round_winner].name} won the round!")

	def deal_hands(self) -> None:
		for player in self.players:
			for i in range(self.NUM_CARDS_IN_DEAL):
				player.hand.append(self.deck.pop_end())
			player.hand.sort_rank()
		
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
		for player_num, player in enumerate(self.players):
			is_active: str = " "
			hand: str = player.hand.str(redacted=redact_other_player_hands and (player_num != self.current_player_turn))
			if player_num == self.current_player_turn:
				is_active = "-"
			playouts = ""
			if player.has_played_out():
				playouts = f"\t  Playouts: {player.playout_cards_str()}"
			print(f"{is_active} {player.name}'s hand: {hand}{playouts}")

	# @staticmethod
	# def _redacted_cardlist_str(length: int = 1) -> str:
	# 	blanks: list[str] = []
	# 	for i in range(length):
	# 		blanks.append("**")
	# 	items = ", ".join(blanks)
	# 	return f"[{items}]"

	# @staticmethod
	# def _indexed_cardlist_str(list: CardList) -> str:
	# 	indexed_cards: list[str] = []
	# 	for index, card in enumerate(list):
	# 		indexed_cards.append(f"{index}: {card}")
	# 	return ",  ".join(indexed_cards)

	def run_player_turn(self, player: Player) -> None:
		self.print_game_state(f"{player.name}'s turn", True)
		self._player_turn_draw(player)

		if not player.has_played_out():
			while True:
				print(f"Your hand: {player.hand}")
				play_response = prompt_limited_options("Play your turn.\n  1: Rearrange your hand\n  2: End turn and discard a card\n  3: Play out\n", ["1", "2", "3"])
				match play_response:
					case "1":
						player.rearrange_hand()
					case "2":
						self._player_turn_end(player)
						break
					case "3":
						if player.play_out(Leopold.GAME_STAGES[self.current_stage]):
							self._player_turn_played_out(player)
							break

		else:
			self._player_turn_played_out(player)

	def _player_turn_played_out(self, player: Player) -> None:
		while True:
			print(f"Your hand: {player.hand}")
			print(f"Your Playouts:\n{player.playout_cards_str(multiline_indent=2, stage=Leopold.GAME_STAGES[self.current_stage])}")
			play_response = prompt_limited_options("Play your turn.\n  1: Rearrange your hand\n  2: End turn and discard a card\n  3: Extend a playout\n", ["1", "2", "3"])
			match play_response:
				case "1":
					player.rearrange_hand()
				case "2":
					self._player_turn_end(player)
					break
				case "3":
					print("End a playout is not yet implemented!")
	
	def _player_turn_draw(self, player: Player) -> None:
		draw_response = prompt_limited_options(f"Draw a card.\n  1: Draw random card from deck\n  2: Draw {self.discard.peek()} from discard\n", ["1", "2"])
		match draw_response:
			case "1":
				player.hand.append(self.deck.pop_end())
				print(f"Drew a {player.hand.peek()} from the deck...")
			case "2":
				player.hand.append(self.discard.pop_end())
				print(f"Drew a {player.hand.peek()} from discard...")
			case _:
				raise ValueError("Got invalid value from draw_response")


	def _player_turn_end(self, player: Player) -> None:
		print("Ending turn, pick a card to discard")
		discard_index: int = -1
		indexed_card_string: str = player.hand.str_indexed()

		while True:
			# list cards with index
			print(indexed_card_string)
			# prompt for card index to discard
			try:
				discard_index = int(input("Pick a card to discard: "))
			except ValueError:
				print("Invalid index.")
				continue
			if discard_index >= 0 and discard_index < len(player.hand):
				break
			print("Invalid index.")
		
		# pop card and append to discard stack
		self.discard.append(player.hand.pop(discard_index))





def main():
	try:
		num_players = prompt_player_count()
		game = Leopold(num_players, 0)
		game.start_round()
	except KeyboardInterrupt:
		print("\nAborted...")

if __name__ == "__main__":
	main()
