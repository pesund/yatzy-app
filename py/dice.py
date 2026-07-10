import random


def roll(state):
    if state.rolls_remaining <= 0:
        return
    state.dice = [
        random.randint(1, 6) if not held else current
        for held, current in zip(state.held, state.dice)
    ]
    state.rolls_remaining -= 1
    state.rolls_done += 1


def toggle_hold(state, index):
    if state.rolls_done == 0:
        return
    state.held[index] = not state.held[index]
