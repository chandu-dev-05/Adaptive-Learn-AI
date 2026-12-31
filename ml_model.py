
import db

PASS_MARK = 70


def prepare_dataset():
    attempts = db.run("""
        SELECT id, email, concept, score, created_at
        FROM quiz_attempts
        WHERE score IS NOT NULL
        ORDER BY email, concept, created_at, id
    """)

    if not attempts:
        print("No quiz attempts found.")
        return []

    grouped = {}

    for attempt in attempts:
        key = (attempt["email"], attempt["concept"])
        grouped.setdefault(key, []).append(attempt)

    dataset = []

    for (email, concept), records in grouped.items():
        previous_scores = []

        for attempt in records:
            if previous_scores:
                dataset.append({
                    "concept": concept,
                    "previous_attempts": len(previous_scores),
                    "previous_average": round(
                        sum(previous_scores) / len(previous_scores), 2
                    ),
                    "last_score": previous_scores[-1],
                    "target": int(attempt["score"] >= PASS_MARK)
                })

            previous_scores.append(int(attempt["score"]))

    print("\nPrepared ML dataset:")

    for row in dataset:
        print(row)

    print("\nTotal training examples:", len(dataset))

    return dataset


if __name__ == "__main__":
    prepare_dataset()
