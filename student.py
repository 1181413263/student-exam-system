# student.py
class Student:
    def __init__(self, sid, name, gender, class_num, college):
        self.sid = sid
        self.name = name
        self.gender = gender
        self.class_num = class_num
        self.college = college

    def get_info(self):
        return f"学号:{self.sid}, 姓名:{self.name}, 性别:{self.gender}, 班级:{self.class_num}, 学院:{self.college}"

    def get_basic_info(self):
        return f"{self.name} {self.sid}"