class Student:
    def __init__(self, id, name, age, course, year, avg):
        self.id = id
        self.name = name
        self.age = age
        self.course = course
        self.year = year
        self.avg = avg

    def to_dict(self):
        return self.__dict__