"""Mesure le taux de bonnes réponses sur evaluation/messages.csv."""
import csv
from collections import Counter
from pathlib import Path

from app.classifier import StudentCareClassifier

DATA = Path(__file__).resolve().parent.parent / "evaluation/messages.csv"


def main() -> None:
    with DATA.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file, delimiter=";"))

    classifier = StudentCareClassifier()
    total, correct = Counter(), Counter()

    for row in rows:
        expected = row["categorie"]
        result = classifier.predict(row["message"])
        total[expected] += 1
        if result["category"] == expected:
            correct[expected] += 1
        else:
            print(f"ERREUR  {row['message']}")
            print(f"        attendu : {expected}")
            print(f"        obtenu  : {result['category']} ({result['score']:.0%})")

    print("\nRésultats par catégorie")
    for category, count in total.items():
        print(f"  {category} : {correct[category]}/{count}")
    print(f"\nTotal : {sum(correct.values())}/{len(rows)} "
          f"({sum(correct.values()) / len(rows):.0%})")


if __name__ == "__main__":
    main()