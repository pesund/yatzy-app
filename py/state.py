from scoring import CATEGORIES

MAX_ROLLS = 3


def new_scorecard():
    return {c: None for c in CATEGORIES}


class GameState:
    def __init__(self, player_names):
        self.players = list(player_names)
        self.scorecards = [new_scorecard() for _ in self.players]
        self.current_player_index = 0
        self.dice = [1, 1, 1, 1, 1]
        self.held = [False] * 5
        self.rolls_remaining = MAX_ROLLS
        self.rolls_done = 0

    @property
    def current_scorecard(self):
        return self.scorecards[self.current_player_index]

    @property
    def current_player_name(self):
        return self.players[self.current_player_index]

    def start_turn(self):
        self.dice = [1, 1, 1, 1, 1]
        self.held = [False] * 5
        self.rolls_remaining = MAX_ROLLS
        self.rolls_done = 0

    def advance_turn(self):
        self.current_player_index = (self.current_player_index + 1) % len(self.players)
        self.start_turn()

    def is_game_over(self):
        return all(
            all(v is not None for v in scorecard.values())
            for scorecard in self.scorecards
        )

    def winners(self):
        from scoring import total_score
        totals = [total_score(sc) for sc in self.scorecards]
        best = max(totals)
        return [self.players[i] for i, t in enumerate(totals) if t == best]
