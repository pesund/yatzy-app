from scoring import score_category


def lock_category(state, category):
    scorecard = state.current_scorecard
    if scorecard[category] is not None:
        return
    scorecard[category] = score_category(category, state.dice)
    if state.is_game_over():
        return
    state.advance_turn()
