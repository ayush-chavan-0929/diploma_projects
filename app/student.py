"""
student.py

Defines the Student class.
"""

from dataclasses import dataclass


@dataclass
class Student:
    name: str
    roll: int
    marks: float

    def to_file_string(self) -> str:
        """
        Convert student object to a string for saving in file.
        """
        return f"{self.roll},{self.name},{self.marks}"

    @staticmethod
    def from_file_string(line: str):
        """
        Create a Student object from a line in the file.
        """
        roll, name, marks = line.strip().split(",")
        return Student(
            name=name,
            roll=int(roll),
            marks=float(marks)
        )

    def __str__(self):
        return (
            f"Roll : {self.roll}\n"
            f"Name : {self.name}\n"
            f"Marks: {self.marks}"
        )