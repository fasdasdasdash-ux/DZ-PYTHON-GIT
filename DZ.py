class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        
    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return "Ошибка"
        
        if course not in self.courses_in_progress:
            return "Ошибка"
        
        if course not in lecturer.courses_attached:
            return "Ошибка"
        
        if grade < 0 or grade > 10:
            return "Ошибка"
        
        if course not in lecturer.grades:
            lecturer.grades[course] = []
        lecturer.grades[course].append(grade)
        return "None"
    
    def average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades)
    
    def __str__(self):
        avg = self.average_grade()
        courses_in_progress = ', '.join(self.courses_in_progress)
        finished_courses = ', '.join(self.finished_courses)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")
    
    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        
    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"
        
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
    
    def average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades)
    
    def __str__(self):
        avg = self.average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg}")
    
    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
    
    def __str__(self):
        return super().__str__()

def average_student_grade(students_list, course_name):
    if not students_list:
        return 0
    
    total_grades = []
    for student in students_list:
        if course_name in student.grades:
            total_grades.extend(student.grades[course_name])
    
    if not total_grades:
        return 0
    
    return sum(total_grades) / len(total_grades)

def average_lecturer_grade(lecturers_list, course_name):
    if not lecturers_list:
        return 0
    
    total_grades = []
    for lecturer in lecturers_list:
        if course_name in lecturer.grades:
            total_grades.extend(lecturer.grades[course_name])
    
    if not total_grades:
        return 0
    
    return sum(total_grades) / len(total_grades)


print("\nЗадание №1")
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor))  # True
print(isinstance(reviewer, Mentor))  # True
print(lecturer.courses_attached)     # []
print(reviewer.courses_attached)     # []

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')
 
student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print("\nЗадание №2")
print(student.rate_lecture(lecturer, 'Python', 7))   # None
print(student.rate_lecture(lecturer, 'Java', 8))     # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))      # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))   # Ошибка
 
print(lecturer.grades)  # {'Python': [7]} 

some_reviewer = Reviewer('Some', 'Buddy')
some_lecturer = Lecturer('Some', 'Buddy')
some_student = Student('Ruoy', 'Eman', 'male')
some_student.courses_in_progress = ['Python', 'Git']
some_student.finished_courses = ['Введение в программирование']
some_student.grades = {'Python': [10, 9, 10], 'Git': [9, 10]}
some_lecturer.grades = {'Python': [10, 10, 9], 'Java': [10, 10]}

print("\nЗадание №3")
print(some_reviewer)
print()
print(some_lecturer)
print()
print(some_student)

print("\nЗадание №4")
print("-" * 30)

# 2 экземпляра каждого класса
reviewer1 = Reviewer('Анна', 'Смирнова')
reviewer2 = Reviewer('Дмитрий', 'Козлов')

lecturer1 = Lecturer('Елена', 'Петрова')
lecturer2 = Lecturer('Алексей', 'Соколов')

student1 = Student('Мария', 'Иванова', 'female')
student2 = Student('Сергей', 'Васильев', 'male')

# Курсы лекторам
lecturer1.courses_attached += ['Python', 'Java']
lecturer2.courses_attached += ['Python', 'JavaScript']

# Курсы студентам
student1.courses_in_progress += ['Python', 'Java']
student1.finished_courses += ['Введение в программирование']

student2.courses_in_progress += ['Python', 'JavaScript']
student2.finished_courses += ['Введение в программирование']

# Оценки студентам за ДЗ
student1.grades = {
    'Python': [9, 10, 8, 9],
    'Java': [8, 9, 10]
}

student2.grades = {
    'Python': [7, 8, 9, 8],
    'JavaScript': [9, 9, 10]
}

# Студенты выставляют оценки лекторам
print("Выставление оценок лекторам:")
print(student1.rate_lecture(lecturer1, 'Python', 10))
print(student1.rate_lecture(lecturer1, 'Java', 9))
print(student2.rate_lecture(lecturer1, 'Python', 8))
print(student2.rate_lecture(lecturer2, 'Python', 9))
print(student2.rate_lecture(lecturer2, 'JavaScript', 10))

print("\nИнформация о проверяющих:")
print(reviewer1)
print()
print(reviewer2)

print("\nИнформация о лекторах:")
print(lecturer1)
print()
print(lecturer2)

print("\nИнформация о студентах:")
print(student1)
print()
print(student2)

print("\nСравнение лекторов:")
print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")

print("\nСравнение студентов:")
print(f"student1 > student2: {student1 > student2}")

print("\nПодсчет средних оценок по курсам:")
students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

python_student_avg = average_student_grade(students_list, 'Python')
print(f"Средняя оценка за ДЗ по курсу Python: {python_student_avg}")

java_student_avg = average_student_grade(students_list, 'Java')
print(f"Средняя оценка за ДЗ по курсу Java: {java_student_avg}")

python_lecturer_avg = average_lecturer_grade(lecturers_list, 'Python')
print(f"Средняя оценка за лекции по курсу Python: {python_lecturer_avg}")

java_lecturer_avg = average_lecturer_grade(lecturers_list, 'Java')
print(f"Средняя оценка за лекции по курсу Java: {java_lecturer_avg}")