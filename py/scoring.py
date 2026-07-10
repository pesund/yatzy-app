from collections import Counter

CATEGORIES = [
    "ettor", "tvaor", "treor", "fyror", "femmor", "sexor",
    "par", "tva_par", "tretal", "fyrtal",
    "liten_stege", "stor_stege", "kak", "chans", "yatzy",
]

CATEGORY_LABELS = {
    "ettor": "Ettor", "tvaor": "Tvåor", "treor": "Treor",
    "fyror": "Fyror", "femmor": "Femmor", "sexor": "Sexor",
    "par": "Par", "tva_par": "Två par", "tretal": "Tretal", "fyrtal": "Fyrtal",
    "liten_stege": "Liten stege", "stor_stege": "Stor stege",
    "kak": "Kåk", "chans": "Chans", "yatzy": "Yatzy",
}

UPPER_CATEGORIES = ["ettor", "tvaor", "treor", "fyror", "femmor", "sexor"]
UPPER_BONUS_THRESHOLD = 63
UPPER_BONUS_POINTS = 50


def _upper(face):
    return lambda dice: sum(d for d in dice if d == face)


def _par(dice):
    counts = Counter(dice)
    pairs = [face for face, n in counts.items() if n >= 2]
    return max(pairs) * 2 if pairs else 0


def _tva_par(dice):
    counts = Counter(dice)
    pairs = sorted([face for face, n in counts.items() if n >= 2], reverse=True)
    if len(pairs) < 2:
        return 0
    return (pairs[0] + pairs[1]) * 2


def _n_of_a_kind(dice, n):
    counts = Counter(dice)
    matches = [face for face, count in counts.items() if count >= n]
    return max(matches) * n if matches else 0


def _liten_stege(dice):
    return 15 if sorted(dice) == [1, 2, 3, 4, 5] else 0


def _stor_stege(dice):
    return 20 if sorted(dice) == [2, 3, 4, 5, 6] else 0


def _kak(dice):
    counts = sorted(Counter(dice).values(), reverse=True)
    return sum(dice) if counts == [3, 2] else 0


def _chans(dice):
    return sum(dice)


def _yatzy(dice):
    return 50 if len(set(dice)) == 1 else 0


CATEGORY_FUNCS = {
    "ettor": _upper(1), "tvaor": _upper(2), "treor": _upper(3),
    "fyror": _upper(4), "femmor": _upper(5), "sexor": _upper(6),
    "par": _par, "tva_par": _tva_par,
    "tretal": lambda dice: _n_of_a_kind(dice, 3),
    "fyrtal": lambda dice: _n_of_a_kind(dice, 4),
    "liten_stege": _liten_stege, "stor_stege": _stor_stege,
    "kak": _kak, "chans": _chans, "yatzy": _yatzy,
}


def score_category(category, dice):
    return CATEGORY_FUNCS[category](dice)


def upper_subtotal(scorecard):
    return sum(scorecard[c] or 0 for c in UPPER_CATEGORIES if scorecard[c] is not None)


def upper_bonus(scorecard):
    return UPPER_BONUS_POINTS if upper_subtotal(scorecard) >= UPPER_BONUS_THRESHOLD else 0


def total_score(scorecard):
    filled = sum(v for v in scorecard.values() if v is not None)
    return filled + upper_bonus(scorecard)
