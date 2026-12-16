"""AI-written function: average marks of a student, ignoring absent subjects (None).

Prompt given to AI: "Write a Python function that returns a student's average
marks, skipping subjects where the student was absent (None)."

This is the version the AI produced (it looks fine, but has a bug).
"""


def average_marks(marks):
    total = 0
    count = 0
    for m in marks:
        if m is not None:
            total += m
        count += 1          # BUG: counts absent subjects too
    return total / count


if __name__ == "__main__":
    print(average_marks([80, None, 60]))   # expected 70.0
