import json
from data.models import Student, Teacher, Course, CourseStatus, HomeworkSubmission, Homework, Lesson, Module
from datetime import datetime
from logic.school_manager import SchoolManager


class JSONStorage:
    def __init__(self, filepath: str = "school_data.json"):
        self.filepath = filepath

    def save(self, manager: SchoolManager) -> None:
        data = {
            "next_ids": {
                "student": manager._next_student_id,
                "teacher": manager._next_teacher_id,
                "course": manager._next_course_id
            },
            "students": [
                {
                    "student_id": s.student_id,
                    "name": s.name,
                    "email": s.email,
                    "completed_courses": s.completed_courses,
                    "homework_submissions": [
                        {
                            "homework_id": h.homework_id,
                            "student_id": h.student_id,
                            "score": h.score,
                            "submitted_at": h.submitted_at.isoformat() if h.submitted_at else None,
                            "feedback": h.feedback
                        }
                        for h in s.homework_submissions
                    ]
                }
                for s in manager.get_all_students()
            ],
            "teachers": [
                {
                    "teacher_id": t.teacher_id,
                    "name": t.name,
                    "specialization": t.specialization,
                    "completed_courses_history": t.completed_courses_history
                }
                for t in manager.get_all_teachers()
            ],
            "courses": [
                {
                    "course_id": c.course_id,
                    "title": c.title,
                    "topic": c.topic,
                    "status": c.status.value,
                    "enrolled_students": c.enrolled_students,
                    "teacher_id": c.teacher_id,
                    "grades": c.grades,
                    "modules": [
                        {
                            "module_id": m.module_id,
                            "title": m.title,
                            "description": m.description,
                            "lessons": [
                                {
                                    "lesson_id": l.lesson_id,
                                    "title": l.title,
                                    "content": l.content,
                                    "homework": {
                                        "homework_id": l.homework.homework_id,
                                        "title": l.homework.title,
                                        "description": l.homework.description,
                                        "max_score": l.homework.max_score,
                                        "deadline": l.homework.deadline.isoformat() if l.homework.deadline else None
                                    } if l.homework else None
                                }
                                for l in m.lessons
                            ]
                        }
                        for m in c.modules
                    ],
                    "homework_submissions": {
                        str(sid): [
                            {
                                "homework_id": h.homework_id,
                                "student_id": h.student_id,
                                "score": h.score,
                                "submitted_at": h.submitted_at.isoformat() if h.submitted_at else None,
                                "feedback": h.feedback
                            }
                            for h in subs
                        ]
                        for sid, subs in c.homework_submissions.items()
                    },
                    "start_date": c.start_date.isoformat(),
                    "end_date": c.end_date.isoformat() if c.end_date else None
                }
                for c in manager.get_all_courses()
            ]
        }
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load(self, manager: SchoolManager) -> None:
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            return

        manager._next_student_id = data["next_ids"]["student"]
        manager._next_teacher_id = data["next_ids"]["teacher"]
        manager._next_course_id = data["next_ids"]["course"]

        for s_data in data["students"]:
            student = Student(
                student_id=s_data["student_id"],
                name=s_data["name"],
                email=s_data["email"],
                completed_courses=s_data["completed_courses"],
                homework_submissions=[
                    HomeworkSubmission(
                        homework_id=h["homework_id"],
                        student_id=h["student_id"],
                        score=h["score"],
                        submitted_at=datetime.fromisoformat(h["submitted_at"]) if h["submitted_at"] else None,
                        feedback=h["feedback"]
                    )
                    for h in s_data.get("homework_submissions", [])
                ]
            )
            manager._students[student.student_id] = student

        for t_data in data["teachers"]:
            teacher = Teacher(
                teacher_id=t_data["teacher_id"],
                name=t_data["name"],
                specialization=t_data["specialization"],
                completed_courses_history=t_data.get("completed_courses_history", [])
            )
            manager._teachers[teacher.teacher_id] = teacher

        for c_data in data["courses"]:
            modules = []
            for m_data in c_data.get("modules", []):
                lessons = []
                for l_data in m_data.get("lessons", []):
                    homework_data = l_data.get("homework")
                    homework = None
                    if homework_data:
                        homework = Homework(
                            homework_id=homework_data["homework_id"],
                            title=homework_data["title"],
                            description=homework_data["description"],
                            max_score=homework_data["max_score"],
                            deadline=datetime.fromisoformat(homework_data["deadline"]) if homework_data.get("deadline") else None
                        )
                    lesson = Lesson(
                        lesson_id=l_data["lesson_id"],
                        title=l_data["title"],
                        content=l_data["content"],
                        homework=homework
                    )
                    lessons.append(lesson)
                module = Module(
                    module_id=m_data["module_id"],
                    title=m_data["title"],
                    description=m_data["description"],
                    lessons=lessons
                )
                modules.append(module)

            homework_submissions = {}
            for sid_str, subs_list in c_data.get("homework_submissions", {}).items():
                sid = int(sid_str)
                homework_submissions[sid] = [
                    HomeworkSubmission(
                        homework_id=h["homework_id"],
                        student_id=h["student_id"],
                        score=h["score"],
                        submitted_at=datetime.fromisoformat(h["submitted_at"]) if h["submitted_at"] else None,
                        feedback=h["feedback"]
                    )
                    for h in subs_list
                ]

            course = Course(
                course_id=c_data["course_id"],
                title=c_data["title"],
                topic=c_data["topic"],
                status=CourseStatus(c_data["status"]),
                enrolled_students=c_data["enrolled_students"],
                teacher_id=c_data.get("teacher_id"),
                grades=c_data.get("grades", {}),
                modules=modules,
                homework_submissions=homework_submissions,
                start_date=datetime.fromisoformat(c_data["start_date"]) if "start_date" in c_data else datetime.now(),
                end_date=datetime.fromisoformat(c_data["end_date"]) if c_data.get("end_date") else None
            )
            manager._courses[course.course_id] = course