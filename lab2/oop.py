records = [
    ("S01", 85, 90, 78),
    ("S02", 70, 65, 72),
    ("S03", 92, 88, 95),
    ("S04", 60, 74, 68),
    ("S05", 79, 81, 84),
]


class Student:
    def __init__(self, sid, scores):
        self.sid = sid
        self.scores = scores

    def average(self):
        return sum(self.scores) / len(self.scores)

    def status(self):
        return "PASSED" if self.average() >= 75 else "FAILED"


def summary(students):
    for student in students:
        print(f"{student.sid}: {student.average():.2f} - {student.status()}")
    class_avg = sum(student.average() for student in students) / len(students)
    print(f"Class average: {class_avg:.2f}")


if __name__ == "__main__":
    students = [Student(rec[0], rec[1:]) for rec in records]
    summary(students)
