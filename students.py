from typing import Dict

class Student:
    def __init__(self, name: str, subject_scores: Dict[str, float]):
        self.name = name
        self.subject_scores = subject_scores
        self.average = self.calculate_average()
        self.grade = self.calculate_grade()

    def calculate_average(self) -> float:
        if not self.subject_scores:
            return 0.0
        return sum(self.subject_scores.values()) / len(self.subject_scores)

    def calculate_grade(self) -> str:
        avg = self.average
        if avg >= 70:
            return "A"
        elif avg >= 60:
            return "B"
        elif avg >= 50:
            return "C"
        elif avg >= 45:
            return "D"
        elif avg >= 40:
            return "E"
        else:
            return "F"

    def to_dict(self):
        return {
            "name": self.name,
            "subject_scores": self.subject_scores,
            "average": self.average,
            "grade": self.grade
        }
