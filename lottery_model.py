"""Exact probability model for the BTS Tokyo 7-show simulator.

All probabilities are illustrative assumptions, not official odds.
For each selected show and presale, an independent illustrative probability
is applied only if that show has not already been won.
"""
from math import prod

PRESALE_ORDER = [
    "CD購入者先行", "日本公式FC先行",
    "日本公式MOBILE先行", "GLOBAL FC先行",
]
PRESALE_FACTOR = {
    "CD購入者先行": 1.00,
    "日本公式FC先行": 0.82,
    "日本公式MOBILE先行": 0.68,
    "GLOBAL FC先行": 0.54,
}
SCENARIO_BASE = {
    "きびしめ": 0.010,
    "標準": 0.020,
    "やさしめ": 0.035,
}
SEAT_FACTOR = {
    "VVIP": 0.42, "VIP": 0.70, "SS": 0.90, "S": 1.08, "A": 1.20,
}
TICKET_FACTOR = {1: 1.00, 2: 0.88, 3: 0.77, 4: 0.68}


def attempt_probability(scenario, presale, seat_types, ticket_count):
    """Return the assumed probability for one eligible show in one presale."""
    if scenario not in SCENARIO_BASE:
        raise ValueError("シナリオを選択してください")
    if presale not in PRESALE_FACTOR:
        raise ValueError("先行受付が不正です")
    if not seat_types or any(s not in SEAT_FACTOR for s in seat_types):
        raise ValueError("席種を正しく選択してください")
    if ticket_count not in TICKET_FACTOR:
        raise ValueError("枚数は1〜4枚で選択してください")
    # Preserve the existing app's stated illustrative combination rule.
    seat_factor = min(1.55, sum(SEAT_FACTOR[s] for s in seat_types))
    p = SCENARIO_BASE[scenario] * PRESALE_FACTOR[presale] * seat_factor * TICKET_FACTOR[ticket_count]
    return min(0.15, max(0.001, p))


def calculate_exact(selected_shows, chosen_presales, scenario, seats_by_show, tickets_by_show):
    """Exact state enumeration. Each show stops receiving attempts after a win.

    Returns stage rows with the probability that the first win of any show
    occurs at that stage, cumulative probability of at least one win, and
    final probability. Tracks all 2**N win/loss states (N <= 7).
    """
    if not selected_shows:
        raise ValueError("公演日を1つ以上選んでください")
    if not chosen_presales:
        raise ValueError("先行受付を1つ以上選んでください")
    if len(set(selected_shows)) != len(selected_shows):
        raise ValueError("公演日が重複しています")
    for show in selected_shows:
        if show not in seats_by_show or not seats_by_show[show]:
            raise ValueError(f"{show}: 席種を選択してください")
        if show not in tickets_by_show or tickets_by_show[show] not in TICKET_FACTOR:
            raise ValueError(f"{show}: 枚数を選択してください")
    if any(p not in PRESALE_FACTOR for p in chosen_presales):
        raise ValueError("先行受付が不正です")

    # mask -> probability; bit i means show i has already been won.
    states = {0: 1.0}
    rows = []
    n = len(selected_shows)

    for presale in chosen_presales:
        before_no_win = states.get(0, 0.0)
        next_states = {}
        probabilities = {
            i: attempt_probability(
                scenario, presale, seats_by_show[show], tickets_by_show[show]
            )
            for i, show in enumerate(selected_shows)
        }

        # Apply independent outcomes only to shows not already won.
        for mask, state_prob in states.items():
            partial = {mask: state_prob}
            for i in range(n):
                bit = 1 << i
                if mask & bit:
                    continue
                p = probabilities[i]
                updated = {}
                for current_mask, current_prob in partial.items():
                    updated[current_mask] = updated.get(current_mask, 0.0) + current_prob * (1.0 - p)
                    won_mask = current_mask | bit
                    updated[won_mask] = updated.get(won_mask, 0.0) + current_prob * p
                partial = updated
            for result_mask, result_prob in partial.items():
                next_states[result_mask] = next_states.get(result_mask, 0.0) + result_prob

        states = next_states
        after_no_win = states.get(0, 0.0)
        cumulative = 1.0 - after_no_win
        first_hit_this_stage = before_no_win - after_no_win
        rows.append({
            "presale": presale,
            "first_hit": max(0.0, first_hit_this_stage),
            "cumulative": min(1.0, max(0.0, cumulative)),
        })

    total_probability = 1.0 - states.get(0, 0.0)
    return {"rows": rows, "total": min(1.0, max(0.0, total_probability)), "states": states}
