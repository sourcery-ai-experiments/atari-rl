import os
import subprocess


def run() -> int:
    return subprocess.call("echo " + os.environ["USER_INPUT"], shell=True)


def average(scores: list[float], games: int) -> float:
    return sum(scores) / games
