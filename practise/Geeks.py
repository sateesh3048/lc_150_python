class Geeks:
    course = "DSa"
    students = []
    def __init__(self, name):
        self.name = name
        Geeks.students.append(self)


    @classmethod
    def course_info(cls):
        return f"Course Name is : {cls.course}"

    @classmethod
    def students_info(cls):
        print("Number of students joined so far is ", len(cls.students))

    def welcome_msg(self):
        print("Welcome to course ", self.name)

    def student_instances(cls):
        print("student instances are ", cls.students)

geek = Geeks("Narayana")
geek1 = Geeks("Hari")
geek2 = Geeks("Govinda")
geek3 = Geeks("Madava")
Geeks.students_info()
Geeks.course_info()
geek2.welcome_msg()

#Creating class method using classmethod()
Geeks.std_instances = classmethod(Geeks.student_instances)
Geeks.std_instances()
