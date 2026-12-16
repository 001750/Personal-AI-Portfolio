"""Fixed version of average_marks_ai.py, with tests that prove the fix."""


def average_marks(marks):
    scored = [m for m in marks if m is not None]
    if not scored:                      # also avoids ZeroDivisionError
        return None
    return sum(scored) / len(scored)


def test():
    assert average_marks([80, None, 60]) == 70.0      # failed before the fix (gave 46.67)
    assert average_marks([50, 50]) == 50.0
    assert average_marks([None, None]) is None
    assert average_marks([]) is None
    print("all tests passed")


if __name__ == "__main__":
    test()
