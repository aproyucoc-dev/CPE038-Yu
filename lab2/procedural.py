records = [
    ("S01", 85, 90, 78),
    ("S02", 70, 65, 72),
    ("S03", 92, 88, 95),
    ("S04", 60, 74, 68),
    ("S05", 79, 81, 84),
]


def average(record):
    scores = record[1:]
    return sum(scores) / len(scores)


def summary(records):
    averages = []
    for record in records:
        sid = record[0]
        avg = average(record)
        status = "PASSED" if avg >= 75 else "FAILED"
        print(f"{sid}: {avg:.2f} - {status}")
        averages.append(avg)
    class_avg = sum(averages) / len(averages)
    print(f"Class average: {class_avg:.2f}")


if __name__ == "__main__":
    summary(records)
