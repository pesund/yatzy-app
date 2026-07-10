from pyscript import document
from pyodide.ffi import create_proxy

import dice
import turn
import ui
from state import GameState

APP = {"state": None, "player_count": 2}


def update_player_count(delta):
    APP["player_count"] = max(1, min(4, APP["player_count"] + delta))
    document.getElementById("player-count").innerText = str(APP["player_count"])


def on_player_minus(event):
    update_player_count(-1)


def on_player_plus(event):
    update_player_count(1)


def start_game(event):
    names = [f"Spelare {i + 1}" for i in range(APP["player_count"])]
    APP["state"] = GameState(names)
    document.getElementById("setup-screen").classList.add("hidden")
    document.getElementById("game-over-screen").classList.add("hidden")
    document.getElementById("game-screen").classList.remove("hidden")
    ui.render_all(APP["state"])


def on_roll(event):
    state = APP["state"]
    dice.roll(state)
    ui.render_all(state)


def on_die_click(index):
    state = APP["state"]
    dice.toggle_hold(state, index)
    ui.render_all(state)


def on_scorecard_click(event):
    state = APP["state"]
    if state is None:
        return
    category = event.target.getAttribute("data-category")
    if not category:
        return
    turn.lock_category(state, category)
    ui.render_all(state)


def new_game(event):
    document.getElementById("game-over-screen").classList.add("hidden")
    document.getElementById("setup-screen").classList.remove("hidden")


def wire_events():
    document.getElementById("player-minus").addEventListener("click", create_proxy(on_player_minus))
    document.getElementById("player-plus").addEventListener("click", create_proxy(on_player_plus))
    document.getElementById("start-btn").addEventListener("click", create_proxy(start_game))
    document.getElementById("roll-btn").addEventListener("click", create_proxy(on_roll))
    document.getElementById("new-game-btn").addEventListener("click", create_proxy(new_game))
    document.getElementById("scorecard-container").addEventListener("click", create_proxy(on_scorecard_click))
    for i in range(5):
        die = document.querySelector(f'.die[data-index="{i}"]')
        die.addEventListener("click", create_proxy(lambda event, idx=i: on_die_click(idx)))


def show_app():
    document.getElementById("loading").classList.add("hidden")
    document.getElementById("setup-screen").classList.remove("hidden")


wire_events()
show_app()
