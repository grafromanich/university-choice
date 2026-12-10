"""Подбор направления по интересам. Запуск: python choice.py --help."""
import argparse
import csv
from pathlib import Path
KEYS = ("math", "code", "people", "economy")
def rank(programs, interests, subjects):
    if len(interests) != len(KEYS) or any(x < 0 or x > 5 for x in interests):
        raise ValueError("Нужны четыре оценки от 0 до 5")
    if not sum(interests):
        raise ValueError("Хотя бы один интерес должен иметь ненулевой вес")
    ranked = []
    for item in programs:
        required = set(item["subjects"].split("+"))
        if not required.issubset(subjects):
            continue
        contributions = [w * int(item[k]) for w, k in zip(interests, KEYS)]
        score = 100 * sum(contributions) / (5 * sum(interests))
        ranked.append((score, item["program"], KEYS[contributions.index(max(contributions))]))
    return sorted(ranked, key=lambda x: (-x[0], x[1]))
def main():
    parser = argparse.ArgumentParser(description="Сравнить направления в учебном каталоге")
    parser.add_argument("--interests", nargs=4, type=int, required=True, metavar=("МАТ", "КОД", "ЛЮДИ", "ЭКОН"))
    parser.add_argument("--subjects", nargs="+", required=True, help="Сданные предметы из учебного каталога")
    args = parser.parse_args()
    with Path(__file__).with_name("programs.csv").open(encoding="utf-8-sig", newline="") as src:
        try:
            rows = rank(csv.DictReader(src), args.interests, set(args.subjects))
        except ValueError as exc:
            parser.error(str(exc))
    labels={"math":"математика","code":"программирование","people":"общение","economy":"экономика"}
    for score, name, key in rows:
        print(f"{score:5.1f} %  {name}  (ведущий вклад: {labels[key]})")
    if not rows:
        print("Для указанного набора предметов в учебном каталоге совпадений нет.")
if __name__ == "__main__":
    main()
