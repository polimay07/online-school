from logic.school_manager import SchoolManager


def seed_database(manager: SchoolManager):
    t1 = manager.add_teacher("Иван Петров", "Python Development")
    t2 = manager.add_teacher("Мария Сидорова", "Web Development")
    t3 = manager.add_teacher("Алексей Иванов", "Data Science")

    s1 = manager.add_student("Анна Козлова", "anna@mail.ru")
    s2 = manager.add_student("Борис Николаев", "boris@mail.ru")
    s3 = manager.add_student("Виктория Смирнова", "vika@mail.ru")
    s4 = manager.add_student("Григорий Волков", "grigory@mail.ru")
    s5 = manager.add_student("Дарья Лебедева", "darya@mail.ru")

    c1 = manager.create_course("Python Basics", "Основы Python")
    c2 = manager.create_course("Advanced Python", "Продвинутый Python")
    c3 = manager.create_course("Web Development", "HTML/CSS/JS")
    c4 = manager.create_course("Data Analysis", "Анализ данных")
    c5 = manager.create_course("Machine Learning", "Машинное обучение")

    manager.assign_teacher(c1.course_id, t1.teacher_id)
    manager.assign_teacher(c2.course_id, t1.teacher_id)
    manager.assign_teacher(c3.course_id, t2.teacher_id)
    manager.assign_teacher(c4.course_id, t3.teacher_id)
    manager.assign_teacher(c5.course_id, t3.teacher_id)

    for student in [s1, s2, s3, s4, s5]:
        manager.enroll_student(c1.course_id, student.student_id)
        manager.enroll_student(c2.course_id, student.student_id)

    for student in [s1, s2, s3]:
        manager.enroll_student(c3.course_id, student.student_id)

    for student in [s4, s5]:
        manager.enroll_student(c4.course_id, student.student_id)
        manager.enroll_student(c5.course_id, student.student_id)

    manager.add_module(c1.course_id, "Введение в Python", "Основы синтаксиса")
    manager.add_lesson(c1.course_id, 1, "Переменные и типы данных", "Изучаем int, str, bool...")
    manager.add_lesson(c1.course_id, 1, "Условные операторы", "if, elif, else")

    manager.add_module(c1.course_id, "Структуры данных", "Списки, словари, кортежи")
    manager.add_lesson(c1.course_id, 2, "Списки и кортежи", "Работа с последовательностями")
    manager.add_lesson(c1.course_id, 2, "Словари и множества", "Хэш-таблицы")

    manager.add_homework_to_lesson(c1.course_id, 1, 1,
                                   "ДЗ 1.1: Переменные", "Создайте 5 переменных разных типов", 10)
    manager.add_homework_to_lesson(c1.course_id, 1, 2,
                                   "ДЗ 1.2: Условия", "Напишите калькулятор", 10)

    for student in [s1, s2, s3, s4, s5]:
        manager.add_grade(c1.course_id, student.student_id, 5)
        manager.add_grade(c1.course_id, student.student_id, 4)
        manager.submit_homework(c1.course_id, student.student_id, 1, 1, 9)
        manager.submit_homework(c1.course_id, student.student_id, 1, 2, 8)