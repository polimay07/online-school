from typing import Optional, List, Dict
from data.models import Student, Teacher, Course, CourseStatus, Module, Lesson, Homework, HomeworkSubmission
from datetime import datetime


class SchoolManager:
    def __init__(self):
        self._students: Dict[int, Student] = {}
        self._teachers: Dict[int, Teacher] = {}
        self._courses: Dict[int, Course] = {}
        self._next_student_id = 1
        self._next_teacher_id = 1
        self._next_course_id = 1

    def add_student(self, name: str, email: str) -> Student:
        student = Student(self._next_student_id, name, email)
        self._students[self._next_student_id] = student
        self._next_student_id += 1
        return student

    def get_student(self, student_id: int) -> Optional[Student]:
        return self._students.get(student_id)

    def get_all_students(self) -> List[Student]:
        return list(self._students.values())

    def add_teacher(self, name: str, specialization: str) -> Teacher:
        teacher = Teacher(self._next_teacher_id, name, specialization)
        self._teachers[self._next_teacher_id] = teacher
        self._next_teacher_id += 1
        return teacher

    def get_teacher(self, teacher_id: int) -> Optional[Teacher]:
        return self._teachers.get(teacher_id)

    def get_all_teachers(self) -> List[Teacher]:
        return list(self._teachers.values())

    def create_course(self, title: str, topic: str) -> Course:
        course = Course(self._next_course_id, title, topic)
        self._courses[self._next_course_id] = course
        self._next_course_id += 1
        return course

    def get_course(self, course_id: int) -> Optional[Course]:
        return self._courses.get(course_id)

    def get_all_courses(self) -> List[Course]:
        return list(self._courses.values())

    def assign_teacher(self, course_id: int, teacher_id: int) -> bool:
        course = self.get_course(course_id)
        teacher = self.get_teacher(teacher_id)
        if course and teacher:
            course.teacher_id = teacher_id
            return True
        return False

    def enroll_student(self, course_id: int, student_id: int) -> bool:
        course = self.get_course(course_id)
        student = self.get_student(student_id)
        if course and student and course.status == CourseStatus.ACTIVE:
            if student_id not in course.enrolled_students:
                course.enrolled_students.append(student_id)
                course.grades[student_id] = []
                course.homework_submissions[student_id] = []
                return True
        return False

    def add_grade(self, course_id: int, student_id: int, grade: int) -> bool:
        course = self.get_course(course_id)
        if course and student_id in course.enrolled_students:
            if 2 <= grade <= 5:
                course.grades[student_id].append(grade)
                return True
        return False

    def complete_course(self, course_id: int) -> bool:
        course = self.get_course(course_id)
        if course and course.status == CourseStatus.ACTIVE:
            course.status = CourseStatus.COMPLETED
            course.end_date = datetime.now()

            for student_id in course.enrolled_students:
                student = self.get_student(student_id)
                if student:
                    grades = course.grades.get(student_id, [])
                    hw_submissions = course.homework_submissions.get(student_id, [])
                    hw_grades = [sub.score for sub in hw_submissions if sub.score is not None]
                    all_grades = grades + hw_grades
                    avg = round(sum(all_grades) / len(all_grades), 2) if all_grades else 0.0
                    student.completed_courses.append({
                        "course_name": course.title,
                        "grades": all_grades,
                        "average": avg
                    })
            return True
        return False

    def get_student_report(self, student_id: int) -> Optional[Dict]:
        student = self.get_student(student_id)
        if not student:
            return None

        current_courses = []
        for course in self._courses.values():
            if student_id in course.enrolled_students and course.status == CourseStatus.ACTIVE:
                grades = course.grades.get(student_id, [])
                hw_submissions = course.homework_submissions.get(student_id, [])
                hw_grades = [sub.score for sub in hw_submissions if sub.score is not None]
                all_grades = grades + hw_grades
                avg = round(sum(all_grades) / len(all_grades), 2) if all_grades else 0.0
                current_courses.append({
                    "course": course.title,
                    "grades": all_grades,
                    "avg": avg
                })

        return {
            "student": student,
            "current_courses": current_courses,
            "completed_courses": student.completed_courses
        }

    def add_module(self, course_id: int, title: str, description: str) -> Optional[Module]:
        course = self.get_course(course_id)
        if course:
            module_id = len(course.modules) + 1
            module = Module(module_id, title, description)
            course.modules.append(module)
            return module
        return None

    def add_lesson(self, course_id: int, module_id: int, title: str, content: str) -> bool:
        course = self.get_course(course_id)
        if course:
            module = next((m for m in course.modules if m.module_id == module_id), None)
            if module:
                lesson_id = len(module.lessons) + 1
                lesson = Lesson(lesson_id, title, content)
                module.lessons.append(lesson)
                return True
        return False

    def add_homework_to_lesson(self, course_id: int, module_id: int, lesson_id: int,
                                title: str, description: str, max_score: int = 10) -> bool:
        course = self.get_course(course_id)
        if course:
            module = next((m for m in course.modules if m.module_id == module_id), None)
            if module:
                lesson = next((l for l in module.lessons if l.lesson_id == lesson_id), None)
                if lesson:
                    homework = Homework(1, title, description, max_score)
                    lesson.homework = homework
                    return True
        return False

    def submit_homework(self, course_id: int, student_id: int, module_id: int,
                       lesson_id: int, score: int) -> bool:
        course = self.get_course(course_id)
        if not course or student_id not in course.enrolled_students:
            return False

        module = next((m for m in course.modules if m.module_id == module_id), None)
        if not module:
            return False

        lesson = next((l for l in module.lessons if l.lesson_id == lesson_id), None)
        if not lesson or not lesson.homework:
            return False

        if score < 0 or score > lesson.homework.max_score:
            return False

        submission = HomeworkSubmission(
            homework_id=lesson.homework.homework_id,
            student_id=student_id,
            score=score,
            submitted_at=datetime.now()
        )

        if student_id not in course.homework_submissions:
            course.homework_submissions[student_id] = []
        course.homework_submissions[student_id].append(submission)

        student = self.get_student(student_id)
        if student:
            student.homework_submissions.append(submission)

        return True

    def get_course_average_grade(self, course_id: int) -> float:
        course = self.get_course(course_id)
        if not course:
            return 0.0

        all_scores = []
        for grades in course.grades.values():
            all_scores.extend(grades)
        for submissions in course.homework_submissions.values():
            for sub in submissions:
                if sub.score is not None:
                    all_scores.append(sub.score)

        return round(sum(all_scores) / len(all_scores), 2) if all_scores else 0.0

    def get_teacher_analytics(self, teacher_id: int) -> Optional[Dict]:
        teacher = self.get_teacher(teacher_id)
        if not teacher:
            return None

        active_courses = []
        completed_courses = []
        total_students = 0
        all_grades = []

        for course in self._courses.values():
            if course.teacher_id == teacher_id:
                if course.status == CourseStatus.ACTIVE:
                    active_courses.append(course)
                    total_students += len(course.enrolled_students)
                    avg = self.get_course_average_grade(course.course_id)
                    if avg > 0:
                        all_grades.append(avg)
                else:
                    completed_courses.append({
                        "title": course.title,
                        "completed_date": course.end_date,
                        "students": len(course.enrolled_students),
                        "average_grade": self.get_course_average_grade(course.course_id)
                    })

        overall_avg = round(sum(all_grades) / len(all_grades), 2) if all_grades else 0.0

        return {
            "teacher": teacher,
            "active_courses_count": len(active_courses),
            "active_courses": active_courses,
            "completed_courses": completed_courses,
            "total_students": total_students,
            "average_student_performance": overall_avg
        }