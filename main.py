def grade_for(mark):
    if not 0 <= mark <= 100:
        raise ValueError("Mark must be between 0 and 100")
    if mark >= 90: return "A"
    if mark >= 80: return "B"
    if mark >= 70: return "C"
    if mark >= 60: return "D"
    return "F"

def main():
    name = input("Student name: ").strip()
    marks = [float(input(f"Mark {i+1}: ")) for i in range(3)]
    average = sum(marks) / len(marks)
    print(f"\n{name}: average={average:.1f}, grade={grade_for(average)}")

if __name__ == "__main__":
    main()
