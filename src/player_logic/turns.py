"""Rolagem, movimento e controle de turno."""
import random


def roll_die(number_of_dice=1):
    total = 0
    for _ in range(number_of_dice):
        total += random.randint(1, 6)
    return total


def move_player(position, steps, perimeter_length):
    new_pos = position + steps
    return min(new_pos, perimeter_length - 1)


def decide_starting_player(num_players=2):
    while True:
        rolls = [roll_die(2) for _ in range(num_players)]
        max_val = max(rolls)
        if rolls.count(max_val) == 1:
            return rolls.index(max_val)