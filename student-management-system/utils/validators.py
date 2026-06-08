class Validators:

    @staticmethod
    def validate_student(s, existing_students=None, ignore_index=None):
        if not s["id"].strip() or not s["name"].strip() or not s["course"].strip():
            return "ID, Name, and Course cannot be empty"

        if existing_students is not None:
            normalized_id = s["id"].strip().lower()
            for idx, existing in enumerate(existing_students):
                if ignore_index is not None and idx == ignore_index:
                    continue
                if existing.get("id", "").strip().lower() == normalized_id:
                    return "A student with that ID already exists"

        try:
            age = int(s["age"])
            if age < 1 or age > 120:
                return "Invalid age"
        except:
            return "Age must be a number"

        try:
            year = int(s["year"])
            if year < 1 or year > 10:
                return "Invalid year level"
        except:
            return "Year must be a number"

        try:
            avg = float(s["avg"])
            if avg < 1.0 or avg > 5.0:
                return "Invalid grade (1.0 - 5.0)"
        except:
            return "Average must be a number"

        return None