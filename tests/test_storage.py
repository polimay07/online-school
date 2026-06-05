import unittest
import os
from logic.school_manager import SchoolManager
from data.storage import JSONStorage


class TestJSONStorage(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_data.json"
        self.manager = SchoolManager()
        self.storage = JSONStorage(self.test_file)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_save_and_load(self):
        self.manager.add_student("Иван", "ivan@mail.ru")
        self.manager.add_teacher("Петр", "Python")
        course = self.manager.create_course("Python", "Основы")
        self.storage.save(self.manager)

        new_manager = SchoolManager()
        self.storage.load(new_manager)

        self.assertEqual(len(new_manager.get_all_students()), 1)
        self.assertEqual(len(new_manager.get_all_teachers()), 1)
        self.assertEqual(len(new_manager.get_all_courses()), 1)
        self.assertEqual(new_manager.get_all_students()[0].name, "Иван")

    def test_load_nonexistent_file(self):
        new_manager = SchoolManager()
        self.storage.load(new_manager)
        self.assertEqual(len(new_manager.get_all_students()), 0)


if __name__ == '__main__':
    unittest.main()