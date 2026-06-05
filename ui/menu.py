from logic.school_manager import SchoolManager
from ui.visualization import StatisticsVisualizer
from data.export_csv import CSVExporter


class SchoolMenu:
    def __init__(self, manager: SchoolManager):
        self.manager = manager
        self.visualizer = StatisticsVisualizer(manager)
        self.exporter = CSVExporter(manager)

    def run(self) -> None:
        print("=== СИСТЕМА УПРАВЛЕНИЯ ОНЛАЙН-ШКОЛОЙ v2.1 ===")
        while True:
            print("\n--- Меню ---")
            print("1. Добавить студента")
            print("2. Добавить преподавателя")
            print("3. Создать курс")
            print("4. Список всех курсов")
            print("5. Зачислить студента на курс")
            print("6. Назначить преподавателя на курс")
            print("7. Выставить оценку")
            print("8. Завершить курс")
            print("9. Отчёт по студенту")
            print("10. Добавить модуль в курс")
            print("11. Добавить урок в модуль")
            print("12. Добавить домашнее задание")
            print("13. Сдать домашнее задание")
            print("14. Отчёт по преподавателю")
            print("15. Экспорт отчёта в CSV")
            print("16. Визуализация статистики студента")
            print("17. Визуализация статистики преподавателя")
            print("0. Выход (с сохранением)")

            choice = input("\nВыберите действие: ").strip()

            try:
                if choice == "1":
                    self._add_student()
                elif choice == "2":
                    self._add_teacher()
                elif choice == "3":
                    self._create_course()
                elif choice == "4":
                    self._list_courses()
                elif choice == "5":
                    self._enroll_student()
                elif choice == "6":
                    self._assign_teacher()
                elif choice == "7":
                    self._add_grade()
                elif choice == "8":
                    self._complete_course()
                elif choice == "9":
                    self._student_report()
                elif choice == "10":
                    self._add_module()
                elif choice == "11":
                    self._add_lesson()
                elif choice == "12":
                    self._add_homework()
                elif choice == "13":
                    self._submit_homework()
                elif choice == "14":
                    self._teacher_report()
                elif choice == "15":
                    self._export_csv()
                elif choice == "16":
                    self._visualize_student()
                elif choice == "17":
                    self._visualize_teacher()
                elif choice == "0":
                    print("До свидания!")
                    break
                else:
                    print("Неверный выбор")
            except Exception as e:
                print(f"Ошибка: {e}")

    def _add_student(self):
        name = input("Имя студента: ").strip()
        email = input("Email студента: ").strip()
        student = self.manager.add_student(name, email)
        print(f"✅ Студент добавлен. ID: {student.student_id}")

    def _add_teacher(self):
        name = input("Имя преподавателя: ").strip()
        spec = input("Специализация: ").strip()
        teacher = self.manager.add_teacher(name, spec)
        print(f"✅ Преподаватель добавлен. ID: {teacher.teacher_id}")

    def _create_course(self):
        title = input("Название курса: ").strip()
        topic = input("Тема курса: ").strip()
        course = self.manager.create_course(title, topic)
        print(f"✅ Курс создан. ID: {course.course_id}")

    def _list_courses(self):
        courses = self.manager.get_all_courses()
        if not courses:
            print("Курсов нет")
            return
        for c in courses:
            teacher = self.manager.get_teacher(c.teacher_id) if c.teacher_id else None
            teacher_name = teacher.name if teacher else "не назначен"
            modules_count = len(c.modules)
            lessons_count = sum(len(m.lessons) for m in c.modules)
            print(f"  ID {c.course_id}: '{c.title}' ({c.topic}) - {c.status.value}")
            print(f"    Преподаватель: {teacher_name} | Студентов: {len(c.enrolled_students)}")
            print(f"    Модулей: {modules_count} | Уроков: {lessons_count}")

    def _enroll_student(self):
        course_id = int(input("ID курса: "))
        student_id = int(input("ID студента: "))
        if self.manager.enroll_student(course_id, student_id):
            print("✅ Студент зачислен")
        else:
            print(" Ошибка зачисления")

    def _assign_teacher(self):
        course_id = int(input("ID курса: "))
        teacher_id = int(input("ID преподавателя: "))
        if self.manager.assign_teacher(course_id, teacher_id):
            print("✅ Преподаватель назначен")
        else:
            print(" Ошибка назначения")

    def _add_grade(self):
        course_id = int(input("ID курса: "))
        student_id = int(input("ID студента: "))
        grade = int(input("Оценка (2-5): "))
        if self.manager.add_grade(course_id, student_id, grade):
            print("✅ Оценка выставлена")
        else:
            print("❌ Ошибка")

    def _complete_course(self):
        course_id = int(input("ID курса для завершения: "))
        if self.manager.complete_course(course_id):
            print("✅ Курс завершён")
        else:
            print("❌ Ошибка")

    def _student_report(self):
        student_id = int(input("ID студента: "))
        report = self.manager.get_student_report(student_id)
        if not report:
            print("Студент не найден")
            return

        student = report["student"]
        print(f"\n=== Отчёт: {student.name} ({student.email}) ===")

        print("\nТекущие курсы:")
        if not report["current_courses"]:
            print("  Нет активных курсов")
        for cc in report["current_courses"]:
            print(f"  - {cc['course']}: оценки {cc['grades']}, средний балл: {cc['avg']}")

        print("\nЗавершённые курсы:")
        if not report["completed_courses"]:
            print("  Нет завершённых курсов")
        for hc in report["completed_courses"]:
            print(f"  - {hc['course_name']}: оценки {hc['grades']}, средний балл: {hc['average']}")

    def _add_module(self):
        course_id = int(input("ID курса: "))
        title = input("Название модуля: ")
        desc = input("Описание модуля: ")
        module = self.manager.add_module(course_id, title, desc)
        if module:
            print(f"✅ Модуль добавлен. ID: {module.module_id}")
        else:
            print("❌ Ошибка")

    def _add_lesson(self):
        course_id = int(input("ID курса: "))
        module_id = int(input("ID модуля: "))
        title = input("Название урока: ")
        content = input("Содержание урока: ")
        if self.manager.add_lesson(course_id, module_id, title, content):
            print("✅ Урок добавлен")
        else:
            print("❌ Ошибка")

    def _add_homework(self):
        course_id = int(input("ID курса: "))
        module_id = int(input("ID модуля: "))
        lesson_id = int(input("ID урока: "))
        title = input("Название ДЗ: ")
        desc = input("Описание ДЗ: ")
        max_score = int(input("Максимальный балл: "))
        if self.manager.add_homework_to_lesson(course_id, module_id, lesson_id, title, desc, max_score):
            print("✅ ДЗ добавлено")
        else:
            print(" Ошибка")

    def _submit_homework(self):
        course_id = int(input("ID курса: "))
        student_id = int(input("ID студента: "))
        module_id = int(input("ID модуля: "))
        lesson_id = int(input("ID урока: "))
        score = int(input("Оценка за ДЗ: "))
        if self.manager.submit_homework(course_id, student_id, module_id, lesson_id, score):
            print("✅ ДЗ сдано")
        else:
            print("❌ Ошибка")

    def _teacher_report(self):
        teacher_id = int(input("ID преподавателя: "))
        analytics = self.manager.get_teacher_analytics(teacher_id)
        if not analytics:
            print("Преподаватель не найден")
            return

        teacher = analytics["teacher"]
        print(f"\n=== Отчёт: {teacher.name} ===")
        print(f"Активных курсов: {analytics['active_courses_count']}")
        print(f"Всего студентов: {analytics['total_students']}")
        print(f"Средняя успеваемость: {analytics['average_student_performance']}")

        print("\nЗавершённые курсы:")
        for cc in analytics['completed_courses']:
            print(f"  - {cc['title']} (студентов: {cc['students']}, средний балл: {cc['average_grade']})")

    def _export_csv(self):
        print("\nТип отчёта:")
        print("1. По студенту")
        print("2. По преподавателю")
        print("3. По курсу")
        choice = input("Выбор: ").strip()

        if choice == "1":
            student_id = int(input("ID студента: "))
            filepath = f"student_{student_id}_report.csv"
            if self.exporter.export_student_report(student_id, filepath):
                print(f"✅ Отчёт сохранён в {filepath}")
            else:
                print("❌ Ошибка")
        elif choice == "2":
            teacher_id = int(input("ID преподавателя: "))
            filepath = f"teacher_{teacher_id}_report.csv"
            if self.exporter.export_teacher_report(teacher_id, filepath):
                print(f"✅ Отчёт сохранён в {filepath}")
            else:
                print("❌ Ошибка")
        elif choice == "3":
            course_id = int(input("ID курса: "))
            filepath = f"course_{course_id}_report.csv"
            if self.exporter.export_course_report(course_id, filepath):
                print(f"✅ Отчёт сохранён в {filepath}")
            else:
                print("❌ Ошибка")

    def _visualize_student(self):
        student_id = int(input("ID студента: "))
        self.visualizer.show_student_statistics(student_id)

    def _visualize_teacher(self):
        teacher_id = int(input("ID преподавателя: "))
        self.visualizer.show_teacher_statistics(teacher_id)