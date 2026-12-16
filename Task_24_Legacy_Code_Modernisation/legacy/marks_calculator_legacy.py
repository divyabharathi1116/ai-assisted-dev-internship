# Legacy Student Marks Calculator (Old Style - Do Not Modify)
# Calculates total, average, grade, and pass/fail status.


def process_marks(m_list):
    if type(m_list) != list or len(m_list) == 0:
        raise ValueError("Bad marks list")

    # Check each mark with basic loop
    clean = []
    i = 0
    while i < len(m_list):
        val = m_list[i]
        if type(val) == bool:
            raise ValueError("Boolean not allowed")
        try:
            num = float(val)
        except Exception:
            raise ValueError("Not a number")
        if num != num or num < 0 or num > 100:
            raise ValueError("Out of range")
        clean.append(num)
        i = i + 1

    # Calculate total with loop 1
    tot = 0.0
    j = 0
    while j < len(clean):
        tot = tot + clean[j]
        j = j + 1

    # Repeated loop 2 for average instead of reusing tot
    s = 0.0
    c = 0
    for x in clean:
        s = s + x
        c = c + 1
    avg = round(s / c, 2)
    tot = round(tot, 2)

    # Fixed grading rule
    if avg >= 90:
        g = "A"
    elif avg >= 75:
        g = "B"
    elif avg >= 60:
        g = "C"
    elif avg >= 50:
        g = "D"
    else:
        g = "Fail"

    if avg >= 50:
        pf = "Pass"
    else:
        pf = "Fail"

    return {
        "total": tot,
        "average": avg,
        "grade": g,
        "status": pf,
    }


if __name__ == "__main__":
    sample = [75, 80, 85]
    print("Legacy result:", process_marks(sample))
