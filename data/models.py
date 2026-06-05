from dataclasses import dataclass, field
from typing import List, Optional, Dict
from enum import Enum
from datetime import datetime


class CourseStatus(Enum):
    ACTIVE = "активен"
    COMPLETED = "завершён"


@dataclass
class Lesson:
    lesson_id: int
    title: str
    content: str
    homework: Optional['Homework'] = None


@dataclass
class Module:
    module_id: int
    title: str
    description: str
    lessons: List[Lesson] = field(default_factory=list)


@dataclass
class Homework:
    homework_id: int
    title: str
    description: str
    max_score: int = 10
    deadline: Optional[datetime] = None


@dataclass
class HomeworkSubmission:
    homework_id: int
    student_id: int
    score: Optional[int] = None
    submitted_at: Optional[datetime] = None
    feedback: str = ""


@dataclass
class Student:
    student_id: int
    name: str
    email: str
    completed_courses: List[Dict] = field(default_factory=list)
    homework_submissions: List[HomeworkSubmission] = field(default_factory=list)


@dataclass
class Teacher:
    teacher_id: int
    name: str
    specialization: str
    completed_courses_history: List[Dict] = field(default_factory=list)


@dataclass
class Course:
    course_id: int
    title: str
    topic: str
    status: CourseStatus = CourseStatus.ACTIVE
    enrolled_students: List[int] = field(default_factory=list)
    teacher_id: Optional[int] = None
    grades: Dict[int, List[int]] = field(default_factory=dict)
    modules: List[Module] = field(default_factory=list)
    homework_submissions: Dict[int, List[HomeworkSubmission]] = field(default_factory=dict)
    start_date: datetime = field(default_factory=datetime.now)
    end_date: Optional[datetime] = None