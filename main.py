"""Случайно распределить участников по командам."""

import argparse
import random


def main() -> None:
    parser = argparse.ArgumentParser(description="Разделение участников на команды")
    parser.add_argument("count", type=int, metavar="ЧИСЛО_КОМАНД")
    parser.add_argument("participants", nargs="+", metavar="ИМЯ")
    parser.add_argument("--seed", type=int, help="число для повторяемого распределения")
    args = parser.parse_args()

    names = [name.strip() for name in args.participants]
    if any(not name for name in names):
        parser.error("Имена участников не могут быть пустыми.")
    if not 1 <= args.count <= len(names):
        parser.error("Число команд должно быть от 1 до числа участников.")

    random.Random(args.seed).shuffle(names)
    for index in range(args.count):
        team = ", ".join(names[index::args.count])
        print(f"Команда {index + 1}: {team}")


if __name__ == "__main__":
    main()
