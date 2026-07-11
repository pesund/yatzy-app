from pyscript import document
from scoring import (
    CATEGORIES, CATEGORY_LABELS, UPPER_CATEGORIES,
    score_category, upper_subtotal, upper_bonus, total_score,
)


def render_dice(state):
    for i in range(5):
        die = document.querySelector(f'.die[data-index="{i}"]')
        face = f"face-{state.dice[i]}" if state.rolls_done > 0 else "face-empty"
        die.className = f"die {face}" + (" held" if state.held[i] else "")


def render_controls(state):
    document.getElementById("turn-indicator").innerText = f"{state.current_player_name}s tur"
    document.getElementById("rolls-left").innerText = f"Kast kvar: {state.rolls_remaining}"
    document.getElementById("roll-btn").disabled = state.rolls_remaining <= 0


def _display_value(category, score):
    if category not in UPPER_CATEGORIES:
        return str(score)
    face = UPPER_CATEGORIES.index(category) + 1
    diff = score - 3 * face
    if diff == 0:
        return "X"
    if diff > 0:
        return f"+{diff}"
    return str(diff)


def _any_nonzero_open(state):
    scorecard = state.current_scorecard
    open_categories = [c for c in CATEGORIES if scorecard[c] is None]
    return any(score_category(c, state.dice) > 0 for c in open_categories)


def _cell_html(state, player_index, category, any_nonzero_open):
    scorecard = state.scorecards[player_index]
    value = scorecard[category]
    if value is not None:
        return f'<td class="filled">{_display_value(category, value)}</td>'
    if player_index == state.current_player_index and state.rolls_done > 0:
        preview = score_category(category, state.dice)
        if any(state.held) and any_nonzero_open and preview == 0:
            return '<td class="open">–</td>'
        return f'<td class="preview" data-category="{category}">{_display_value(category, preview)}</td>'
    return '<td class="open">–</td>'


def render_scorecard(state):
    any_nonzero_open = state.rolls_done > 0 and _any_nonzero_open(state)
    header = "<tr><th></th>" + "".join(f"<th>{name}</th>" for name in state.players) + "</tr>"
    rows = []
    for category in CATEGORIES:
        cells = "".join(_cell_html(state, i, category, any_nonzero_open) for i in range(len(state.players)))
        rows.append(f'<tr><th>{CATEGORY_LABELS[category]}</th>{cells}</tr>')
        if category == "sexor":
            sub_cells = "".join(f"<td>{upper_subtotal(sc)}</td>" for sc in state.scorecards)
            rows.append(f'<tr class="subtotal"><th>Summa övre</th>{sub_cells}</tr>')
            bonus_cells = "".join(f"<td>{upper_bonus(sc)}</td>" for sc in state.scorecards)
            rows.append(f'<tr class="bonus"><th>Bonus (63+)</th>{bonus_cells}</tr>')
    total_cells = "".join(f"<td>{total_score(sc)}</td>" for sc in state.scorecards)
    rows.append(f'<tr class="total"><th>Totalt</th>{total_cells}</tr>')
    document.getElementById("scorecard").innerHTML = header + "".join(rows)


def render_game_over(state):
    if not state.is_game_over():
        document.getElementById("game-over-screen").classList.add("hidden")
        return
    winners = state.winners()
    if len(winners) > 1:
        text = "Oavgjort mellan " + " och ".join(winners)
    else:
        text = f"{winners[0]} vinner!"
    document.getElementById("winner-text").innerText = text
    document.getElementById("game-screen").classList.add("hidden")
    document.getElementById("game-over-screen").classList.remove("hidden")


def render_all(state):
    render_dice(state)
    render_controls(state)
    render_scorecard(state)
    render_game_over(state)
