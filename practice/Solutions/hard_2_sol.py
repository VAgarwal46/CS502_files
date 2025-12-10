class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.courses = {}  # course_name -> grade
    
    def add_grade(self, course, grade):
        """Add a grade for a course"""
        if grade < 0 or grade > 100:
            return "Invalid grade. Must be between 0 and 100."
        self.courses[course] = grade
        return "Grade added successfully."
    
    def get_gpa(self):
        """Calculate GPA on a 4.0 scale"""
        if len(self.courses) == 0:
            return 0.0
        
        total_points = 0
        for grade in self.courses.values():
            if grade >= 90:
                total_points += 4.0
            elif grade >= 80:
                total_points += 3.0
            elif grade >= 70:
                total_points += 2.0
            elif grade >= 60:
                total_points += 1.0
            else:
                total_points += 0.0

        return total_points / len(self.courses)
    
    def get_transcript(self):
        """Get a formatted transcript"""
        if len(self.courses) == 0:
            return "No courses taken yet."
        
        transcript = f"Transcript for {self.name} (ID: {self.student_id})\n"
        transcript += "-" * 40 + "\n"
        
        for course, grade in self.courses.items():
            transcript += f"{course}: {grade}\n"
        
        transcript += "-" * 40 + "\n"
        transcript += f"GPA: {self.get_gpa():.2f}"
        
        return transcript


class StudentDatabase:
    def __init__(self):
        self.students = {}  # student_id -> Student object
    
    def add_student(self, student):
        """Add a student to the database"""
        if self.get_student(student.student_id):
            return f"Student already in database"
        self.students[student.student_id] = student
        return "Student added successfully."
    
    def get_student(self, student_id):
        """Get a student by ID"""
        return self.students.get(student_id)
    
    def calculate_class_average(self, course_name):
        """Calculate the average grade for a specific course"""
        grades = []
        for student in self.students.values():
            if course_name in student.courses:
                grades.append(student.courses[course_name])
        
        if len(grades) == 0:
            return 0
        return sum(grades) / len(grades)
    
    def get_top_students(self, n=3):
        """Get the top n students by GPA"""
        sorted_students = sorted(
            self.students.values(),
            key=lambda s: s.get_gpa(),
            reverse=True
        )
        
        return sorted_students[:n]
    
    def find_students_by_course(self, course_name):
        """Find all students taking a specific course"""
        enrolled = []
        for student in self.students.values():
            if course_name in student.courses:
                enrolled.append(student)
        return enrolled
    
    def get_honor_roll(self, gpa_threshold=3.5):
        """Get students with GPA above threshold"""
        honor_students = []
        for student in self.students.values():
            if student.get_gpa() > gpa_threshold:
                honor_students.append(student)
        return honor_students


def test():
    # Create database
    db = StudentDatabase()
    
    # Create students
    alice = Student("S001", "Alice Smith")
    bob = Student("S002", "Bob Jones")
    charlie = Student("S003", "Charlie Brown")
    
    # Add grades
    alice.add_grade("Math", 95)
    alice.add_grade("English", 88)
    alice.add_grade("Science", 92)
    
    bob.add_grade("Math", 78)
    bob.add_grade("English", 85)
    bob.add_grade("Science", 80)
    
    charlie.add_grade("Math", 90)
    charlie.add_grade("English", 92)
    
    # Add to database
    db.add_student(alice)
    db.add_student(bob)
    db.add_student(charlie)
    
    print("=== Test 1: GPA Calculation ===")
    print(f"Alice's GPA: {alice.get_gpa():.2f}")
    print(f"Expected: ~3.67")
    print()
    
    print("=== Test 2: Duplicate Student (Should warn) ===")
    duplicate_alice = Student("S001", "Alice Duplicate")
    result = db.add_student(duplicate_alice)
    print(result)
    retrieved = db.get_student("S001")
    print(f"Retrieved student name: {retrieved.name}")
    print()
    
    print("=== Test 3: Class Average ===")
    try:
        avg = db.calculate_class_average("Math")
        print(f"Math class average: {avg:.2f}")
        print(f"Expected: ~87.67")
        print()
    except Exception as e:
        print(f"Error: {e}\n")
    
    print("=== Test 4: Class Average for Non-existent Course ===")
    try:
        avg = db.calculate_class_average("History")
        print(f"History class average: {avg:.2f}")
    except Exception as e:
        print(f"Error: {e}")
    print()
    
    print("=== Test 5: Top Students ===")
    top = db.get_top_students(2)
    print("Top 2 students:")
    for student in top:
        print(f"  {student.name}: GPA {student.get_gpa():.2f}")
    print("Expected: Alice, Charlie")
    print()
    
    print("=== Test 6: Honor Roll ===")
    mark = Student("S004", "Mark Lee")
    mark.add_grade("Math", 83)
    mark.add_grade("English", 92)
    db.add_student(mark)
    honor = db.get_honor_roll(3.5)
    print(f"Students on honor roll (GPA above 3.5): {len(honor)}")
    for student in honor:
        print(f"  {student.name}: GPA {student.get_gpa():.2f}")
    print()
    
    print("=== Test 7: Transcript ===")
    print(alice.get_transcript())

test()