import unittest
from logic.school_manager import SchoolManager
from data.models import CourseStatus


class TestSchoolManager(unittest.TestCase):
    def setUp(self):
        self.manager = SchoolManager()

    def test_add_student(self):
        student = self.manager.add_student("Иван", "ivan@mail.ru")
        self.assertEqual(student.name, "Иван")
        self.assertEqual(student.email, "ivan@mail.ru")
        self.assertEqual(student.student_id, 1)

    def test_add_teacher(self):
        teacher = self.manager.add_teacher("Петр", "Python")
        self.assertEqual(teacher.name, "Петр")
        self.assertEqual(teacher.specialization, "Python")

    def test_create_course(self):
        course = self.manager.create_course("Python", "Основы")
        self.assertEqual(course.title, "Python")
        self.assertEqual(course.status, CourseStatus.ACTIVE)

    def test_enroll_student(self):
        student = self.manager.add_student("Иван", "ivan@mail.ru")
        course = self.manager.create_course("Python", "Основы")
        result = self.manager.enroll_student(course.course_id, student.student_id)
        self.assertTrue(result)
        self.assertIn(student.student_id, course.enrolled_students)

    def test_enroll_student_twice(self):
        student = self.manager.add_student("Иван", "ivan@mail.ru")
        course = self.manager.create_course("Python", "Основы")
        self.manager.enroll_student(course.course_id, student.student_id)
        result = self.manager.enroll_student(course.course_id, student.student_id)
        self.assertFalse(result)

    def test_assign_teacher(self):
        teacher = self.manager.add_teacher("Петр", "Python")
        course = self.manager.create_course("Python", "Основы")
        result = self.manager.assign_teacher(course.course_id, teacher.teacher_id)
        self.assertTrue(result)
        self.assertEqual(course.teacher_id, teacher.teacher_id)

    def test_add_grade(self):
        student = self.manager.add_student("Иван", "ivan@mail.ru")
        course = self.manager.create_course("Python", "Основы")
        self.manager.enroll_student(course.course_id, student.student_id)
        result = self.manager.add_grade(course.course_id, student.student_id, 5)
        self.assertTrue(result)
        self.assertIn(5, course.grades[student.student_id])

    def test_add_invalid_grade(self):
        student = self.manager.add_student("Иван", "ivan@mail.ru")
        course = self.manager.create_course("Python", "Основы")
        self.manager.enroll_student(course.course_id, student.student_id)
        result = self.manager.add_grade(course.course_id, student.student_id, 6)
        self.assertFalse(result)

    def test_complete_course(self):
        student = self.manager.add_student("Иван", "ivan@mail.ru")
        course = self.manager.create_course("Python", "Основы")
        self.manager.enroll_student(course.course_id, student.student_id)
        self.manager.add_grade(course.course_id, student.student_id, 5)
        result = self.manager.complete_course(course.course_id)
        self.assertTrue(result)
        self.assertEqual(course.status, CourseStatus.COMPLETED)
        self.assertEqual(len(student.completed_courses), 1)
        self.assertEqual(student.completed_courses[0]["average"], 5.0)

    def test_add_module_and_lesson(self):
        course = self.manager.create_course("Python", "Основы")
        module = self.manager.add_module(course.course_id, "Модуль 1", "Описание")
        self.assertIsNotNone(module)
        self.assertEqual(module.title, "Модуль 1")

        result = self.manager.add_lesson(course.course_id, module.module_id, "Урок 1", "Контент")
        self.assertTrue(result)
        self.assertEqual(len(module.lessons), 1)

    def test_submit_homework(self):
        student = self.manager.add_student("Иван", "ivan@mail.ru")
        course = self.manager.create_course("Python", "Основы")
        self.manager.enroll_student(course.course_id, student.student_id)
        module = self.manager.add_module(course.course_id, "Модуль 1", "Описание")
        self.manager.add_lesson(course.course_id, module.module_id, "Урок 1", "Контент")
        self.manager.add_homework_to_lesson(course.course_id, module.module_id, 1, "ДЗ", "Описание", 10)

        result = self.manager.submit_homework(course.course_id, student.student_id, module.module_id, 1, 9)
        self.assertTrue(result)
        self.assertEqual(len(course.homework_submissions[student.student_id]), 1)

    def test_get_student_report(self):
        student = self.manager.add_student("Иван", "ivan@mail.ru")
        report = self.manager.get_student_report(student.student_id)
        self.assertIsNotNone(report)
        self.assertEqual(report["student"].name, "Иван")

    def test_get_teacher_analytics(self):
        teacher = self.manager.add_teacher("Петр", "Python")
        analytics = self.manager.get_teacher_analytics(teacher.teacher_id)
        self.assertIsNotNone(analytics)
        self.assertEqual(analytics["active_courses_count"], 0)

    def test_get_course_average_grade(self):
        student = self.manager.add_student("Иван", "ivan@mail.ru")
        course = self.manager.create_course("Python", "Основы")
        self.manager.enroll_student(course.course_id, student.student_id)
        self.manager.add_grade(course.course_id, student.student_id, 4)
        self.manager.add_grade(course.course_id, student.student_id, 5)
        avg = self.manager.get_course_average_grade(course.course_id)
        self.assertEqual(avg, 4.5)


if __name__ == '__main__':
    unittest.main()