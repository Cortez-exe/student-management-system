from core.storage import Storage

class StudentService:
    def __init__(self):
        self.students = Storage.load()

    def add(self, student):
        self.students.append(student)
        Storage.save(self.students)

    def update(self, index, student):
        if 0 <= index < len(self.students):
            self.students[index] = student
            Storage.save(self.students)

    def delete(self, index):
        if 0 <= index < len(self.students):
            del self.students[index]
            Storage.save(self.students)

    def get_all(self):
        return self.students