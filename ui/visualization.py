try:
    import matplotlib.pyplot as plt
    import matplotlib
    matplotlib.use('TkAgg')
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False

from logic.school_manager import SchoolManager


class StatisticsVisualizer:
    def __init__(self, manager: SchoolManager):
        self.manager = manager

    def show_student_statistics(self, student_id: int) -> bool:
        if not MATPLOTLIB_AVAILABLE:
            print("❌ Matplotlib не установлен. Установите: pip install matplotlib")
            return False

        report = self.manager.get_student_report(student_id)
        if not report:
            print("Студент не найден")
            return False

        student = report["student"]

        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        fig.suptitle(f'Статистика студента: {student.name}', fontsize=16, fontweight='bold')

        ax1 = axes[0, 0]
        if report["completed_courses"]:
            courses = [c["course_name"] for c in report["completed_courses"]]
            averages = [c["average"] for c in report["completed_courses"]]
            colors = ['#2ecc71' if avg >= 4 else '#f39c12' if avg >= 3 else '#e74c3c' for avg in averages]
            ax1.barh(courses, averages, color=colors)
            ax1.set_xlim(0, 5)
            ax1.set_xlabel('Средний балл')
            ax1.set_title('Успеваемость по завершённым курсам')
            ax1.grid(axis='x', alpha=0.3)
        else:
            ax1.text(0.5, 0.5, 'Нет завершённых курсов', ha='center', va='center', transform=ax1.transAxes)
            ax1.set_title('Успеваемость по завершённым курсам')

        ax2 = axes[0, 1]
        all_grades = []
        for cc in report["completed_courses"]:
            all_grades.extend(cc["grades"])

        if all_grades:
            grades_counts = [all_grades.count(i) for i in range(2, 6)]
            ax2.bar(['2', '3', '4', '5'], grades_counts, color=['#e74c3c', '#f39c12', '#3498db', '#2ecc71'])
            ax2.set_ylabel('Количество')
            ax2.set_title('Распределение оценок')
            ax2.grid(axis='y', alpha=0.3)
        else:
            ax2.text(0.5, 0.5, 'Нет оценок', ha='center', va='center', transform=ax2.transAxes)
            ax2.set_title('Распределение оценок')

        ax3 = axes[1, 0]
        if report["current_courses"]:
            courses = [c["course"] for c in report["current_courses"]]
            current_avgs = [c["avg"] for c in report["current_courses"]]
            ax3.barh(courses, current_avgs, color='#9b59b6')
            ax3.set_xlim(0, 5)
            ax3.set_xlabel('Средний балл')
            ax3.set_title('Текущая успеваемость')
            ax3.grid(axis='x', alpha=0.3)
        else:
            ax3.text(0.5, 0.5, 'Нет активных курсов', ha='center', va='center', transform=ax3.transAxes)
            ax3.set_title('Текущая успеваемость')

        ax4 = axes[1, 1]
        ax4.axis('off')
        completed_count = len(report["completed_courses"])
        current_count = len(report["current_courses"])
        total_hw = len(student.homework_submissions)
        submitted_hw = sum(1 for h in student.homework_submissions if h.submitted_at is not None)

        stats_text = (
            f"\nОБЩАЯ СТАТИСТИКА\n\n"
            f"Завершено курсов: {completed_count}\n"
            f"Активных курсов: {current_count}\n\n"
            f"Домашних заданий:\n"
            f"- Всего: {total_hw}\n"
            f"- Сдано: {submitted_hw}\n"
        )
        ax4.text(0.1, 0.9, stats_text, transform=ax4.transAxes, fontsize=10,
                 verticalalignment='top', fontfamily='monospace',
                 bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

        plt.tight_layout()
        plt.show()
        return True

    def show_teacher_statistics(self, teacher_id: int) -> bool:
        if not MATPLOTLIB_AVAILABLE:
            print("❌ Matplotlib не установлен.")
            return False

        analytics = self.manager.get_teacher_analytics(teacher_id)
        if not analytics:
            print("Преподаватель не найден")
            return False

        teacher = analytics["teacher"]

        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        fig.suptitle(f'Статистика преподавателя: {teacher.name}', fontsize=16, fontweight='bold')

        ax1 = axes[0]
        course_types = ['Активные', 'Завершённые']
        course_counts = [analytics['active_courses_count'], len(analytics['completed_courses'])]
        colors = ['#3498db', '#2ecc71']
        ax1.pie(course_counts, labels=course_types, autopct='%1.1f%%', colors=colors, startangle=90)
        ax1.set_title('Распределение курсов')

        ax2 = axes[1]
        if analytics['active_courses']:
            course_names = [c.title for c in analytics['active_courses']]
            averages = [self.manager.get_course_average_grade(c.course_id) for c in analytics['active_courses']]
            ax2.bar(course_names, averages, color='#9b59b6')
            ax2.set_ylim(0, 5)
            ax2.set_ylabel('Средний балл')
            ax2.set_title('Успеваемость по активным курсам')
            ax2.tick_params(axis='x', rotation=45)
            ax2.grid(axis='y', alpha=0.3)
        else:
            ax2.text(0.5, 0.5, 'Нет активных курсов', ha='center', va='center', transform=ax2.transAxes)
            ax2.set_title('Успеваемость по активным курсам')

        plt.tight_layout()
        plt.show()
        return True