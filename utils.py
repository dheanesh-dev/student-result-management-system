def calculate_result(marks):
    total = sum(marks)
    average = total / len(marks)

    if average >= 85:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 50:
        grade = "C"
    else:
        grade = "D"

    status = "PASS" if average >= 35 else "FAIL"

    return {
        "total": total,
        "average": round(average, 2),
        "grade": grade,
        "status": status
    }