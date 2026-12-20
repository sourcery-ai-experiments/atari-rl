def longest_streak(wins: list[bool]) -> int:
    best = current = 0
    for win in wins:
        current = current + 1 if win else 0
    return best
