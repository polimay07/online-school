import csv
from logic.school_manager import SchoolManager


class CSVExporter:
    def __init__(self, manager: SchoolManager):
        self.manager = manager

    def export_student_report(self, student_id: int, filepath: str) -> bool:
        report = self.manager.get_student_report(student_id)
        if not report:
            return False

        student = report["student"]

        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['ОТЧЁТ ПО СТУДЕНТУ'])
            writer.writerow(['ID', student.student_id])
            writer.writerow(['Имя', student.name])
            writer.writerow(['Email', student.email])
            writer.writerow([])

            writer.writerow(['ТЕКУЩИЕ КУРСЫ'])
            writer.writerow(['Курс', 'Оценки', 'Средний балл'])
            for cc in report["current_courses"]:
                grades_str = ', '.join(map(str, cc['grades']))
                writer.writerow([cc['course'], grades_str, cc['avg']])
            writer.writerow([])

            writer.writerow(['ЗАВЕРШЁННЫЕ КУРСЫ'])
            writer.writerow(['Курс', 'Оценки', 'Средний балл'])
            for hc in report["completed_courses"]:
                grades_str = ', '.join(map(str, hc['grades']))
                writer.writerow([hc['course_name'], grades_str, hc['average']])

        return True

    def export_teacher_report(self, teacher_id: int, filepath: str) -> bool:
        analytics = self.manager.get_teacher_analytics(teacher_id)
        if not analytics:
            return False

        teacher = analytics["teacher"]

        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['ОТЧЁТ ПО ПРЕПОДАВАТЕЛЮ'])
            writer.writerow(['ID', teacher.teacher_id])
            writer.writerow(['Имя', teacher.name])
            writer.writerow(['Специализация', teacher.specialization])
            writer.writerow([])

            writer.writerow(['СТАТИСТИКА'])
            writer.writerow(['Активных курсов', analytics['active_courses_count']])
            writer.writerow(['Всего студентов', analytics['total_students']])
            writer.writerow(['Средняя успеваемость', analytics['average_student_performance']])
            writer.writerow([])

            writer.writerow(['АКТИВНЫЕ КУРСЫ'])
            writer.writerow(['Название', 'Тема', 'Студентов', 'Средняя оценка'])
            for course in analytics['active_courses']:
                avg = self.manager.get_course_average_grade(course.course_id)
                writer.writerow([course.title, course.topic, len(course.enrolled_students), avg])
            writer.writerow([])

            writer.writerow(['ЗАВЕРШЁННЫЕ КУРСЫ'])
            writer.writerow(['Название', 'Дата завершения', 'Студентов', 'Средняя оценка'])
            for cc in analytics['completed_courses']:
                date_str = cc['completed_date'].strftime('%Y-%m-%d') if cc['completed_date'] else 'N/A'
                writer.writerow([cc['title'], date_str, cc['students'], cc['average_grade']])

        return True

    def export_course_report(self, course_id: int, filepath: str) -> bool:
        course = self.manager.get_course(course_id)
        if not course:
            return False

        teacher = self.manager.get_teacher(course.teacher_id) if course.teacher_id else None

        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['ОТЧЁТ ПО КУРСУ'])
            writer.writerow(['ID', course.course_id])
            writer.writerow(['Название', course.title])
            writer.writerow(['Тема', course.topic])
            writer.writerow(['Статус', course.status.value])
            writer.writerow(['Преподаватель', teacher.name if teacher else 'Не назначен'])
            writer.writerow(['Дата начала', course.start_date.strftime('%Y-%m-%d')])
            writer.writerow([])

            writer.writerow(['МОДУЛИ И УРОКИ'])
            writer.writerow(['Модуль', 'Урок', 'Домашнее задание'])
            for module in course.modules:
                for lesson in module.lessons:
                    hw = lesson.homework.title if lesson.homework else 'Нет'
                    writer.writerow([module.title, lesson.title, hw])
            writer.writerow([])

            writer.writerow(['УСПЕВАЕМОСТЬ СТУДЕНТОВ'])
            writer.writerow(['Студент', 'Оценки', 'ДЗ', 'Средний балл'])
            for student_id in course.enrolled_students:
                student = self.manager.get_student(student_id)
                grades = course.grades.get(student_id, [])

                hw_grades = []
                if student_id in course.homework_submissions:
                    for sub in course.homework_submissions[student_id]:
                        if sub.score is not None:
                            hw_grades.append(sub.score)

                all_grades = grades + hw_grades
                avg = round(sum(all_grades) / len(all_grades), 2) if all_grades else 0.0

                writer.writerow([
                    student.name,
                    ', '.join(map(str, grades)),
                    ', '.join(map(str, hw_grades)),
                    avg
                ])

        return True