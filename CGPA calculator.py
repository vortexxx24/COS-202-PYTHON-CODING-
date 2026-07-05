def cgpa_calculator():
    print("CGPA Calculator ")
    num_courses = int(input("Enter number of courses: "))
    total_points = 0
    
    for i in range(1, num_courses + 1):
        score = float(input(f"Enter score for course {i}: "))
        
        
        if score >= 70: points = 5.0
        elif score >= 60: points = 4.0
        elif score >= 50: points = 3.0
        elif score >= 45: points = 2.0
        elif score >= 40: points = 1.0
        else: points = 0.0
        
        total_points += points
        print(f"Course {i} Points: {points}")

    cgpa = total_points / num_courses
    print(f"\nYour Final CGPA is: {cgpa:.2f}")

cgpa_calculator()
