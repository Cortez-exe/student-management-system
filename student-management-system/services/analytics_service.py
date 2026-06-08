class AnalyticsService:

    @staticmethod
    def compute(students):
        if not students:
            return None

        total = len(students)
        avg_all = sum(s["avg"] for s in students) / total
        top = max(students, key=lambda x: x["avg"])

        courses = {}
        for s in students:
            courses[s["course"]] = courses.get(s["course"], 0) + 1

        return {
            "total": total,
            "average": avg_all,
            "top": top,
            "courses": courses
        }