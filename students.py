from typing import Dict

class Student:
    """Class representing a student with name, subject scores, average, and grade."""
    
    def __init__(self, name: str, subject_scores: Dict[str, float]):
        """Initialize a Student instance.
        
        Args:
            name: Student's name.
            subject_scores: Dictionary of subject names and their scores.
        """
        self.name = name
        self.subject_scores = subject_scores
        self.average = self.calculate_average()
        self.grade = self.calculate_grade()

    def calculate_average(self) -> float:
        """Calculate the average of subject scores.
        
        Returns:
            Float representing the average score, or 0.0 if no scores exist.
        """
        if not self.subject_scores:
            return 0.0
        return sum(self.subject_scores.values()) / len(self.subject_scores)

    def calculate_grade(self) -> str:
        """Determine the grade based on the average score.
        
        Returns:
            String representing the grade (A, B, C, D, E, or F).
        """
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

    def to_dict(self) -> dict:
        """Convert Student instance to a dictionary.
        
        Returns:
            Dict with name, subject_scores, average, and grade.
        """
        return {
            "name": self.name,
            "subject_scores": self.subject_scores,
            "average": self.average,
            "grade": self.grade
        }