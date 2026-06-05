import unittest
import os
from logic.school_manager import SchoolManager
from data.export_csv import CSVExporter


class TestCSVExporter(unittest.TestCase):
    def setUp(self):
        self.manager = SchoolManager()
        self.exporter = CSVExporter(self.manager)
        self.test_file = "test_export.csv"

        self.student = self.manager.add_student("Иван", "ivan@mail.ru")
        self.course = self.manager.create_course("Python", "Основы")
        self.manager.enroll_student(self.course.course_id, self.student.student_id)
        self.manager.add_grade(self.course.course_id, self.student.student_id, 5)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_export_student_report(self):
        result = self.exporter.export_student_report(self.student.student_id, self.test_file)
        self.assertTrue(result)
        self.assertTrue(os.path.exists(self.test_file))

    def test_export_nonexistent_student(self):
        result = self.exporter.export_student_report(999, self.test_file)
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()