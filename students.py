"""
Module: students
Description: Implements Software Maintenance layers (Corrective, Adaptive, Perfective, Preventive)
             to handle data processing safely for student record matrices.
"""
from typing import List, Dict, Union

# 1. ADAPTIVE MAINTENANCE: Enforces modern data safety using Python 3.12 Type Hinting structures
StudentData = Dict[str, Union[str, int]]

students: List[StudentData] = [
    {"name": "James", "score": 45},
    {"name": "Deborah", "score": 82},
    {"name": "Emeka", "score": 67},
    {"name": "Aliyu", "score": 58}
]

def average_score(data: List[StudentData]) -> float:
    """
    Computes the mathematical mean arithmetic value from raw records.
    CORRECTIVE MAINTENANCE: Defensively handles empty datasets without division-by-zero crashes.
    """
    if len(data) == 0:
        return 0.0  # Safe recovery fallback flag to prevent errors if the list is empty
    
    total = sum(int(item["score"]) for item in data)
    return total / len(data)

def calculate_median_score(data: List[StudentData]) -> float:
    """
    PERFECTIVE MAINTENANCE: Computes mid-point score evaluation vectors to provide extra statistics.
    """
    if not data:
        return 0.0
    
    # Isolate scores matrix array and sort ascending
    scores = sorted([int(item["score"]) for item in data])
    n = len(scores)
    mid = n // 2
    
    if n % 2 == 0:
        return (scores[mid - 1] + scores[mid]) / 2.0
    return float(scores[mid])

def add_student(name: str, score: int) -> None:
    """Adds a new student element record with strict operational bounds."""
    if not name.strip():
        raise ValueError("Student name element validation error: Blank character sequences are illegal.")
    if not (0 <= score <= 100):
        raise ValueError("Student score element validation error: Values out of bounds.")
    
    students.append({"name": name, "score": score})

def display_formatted_dashboard(data: List[StudentData]) -> None:
    """
    PERFECTIVE MAINTENANCE: Enhances terminal layout readability with a beautiful custom console grid grid.
    """
    print("\n" + "="*45)
    print(f"{'STUDENT METRICS MANAGEMENT ENVIRONMENT':^45}")
    print("="*45)
    print(f"{'Student Name':<25} | {'Score Evaluation':<15}")
    print("-"*45)
    for student in data:
        print(f"{str(student['name']):<25} | {str(student['score']):^15}")
    print("-"*45)
    print(f"System Arithmetic Average : {average_score(data):.2f}")
    print(f"System Statistical Median   : {calculate_median_score(data):.2f}")
    print("="*45 + "\n")

# PREVENTIVE MAINTENANCE: Comprehensive docstrings, clean comments, and localized execution test rigs
if __name__ == "__main__":
    display_formatted_dashboard(students)
