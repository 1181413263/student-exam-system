import os
import random
from student import Student   # 这行必须要有！


class ExamSys:
    """考场管理系统类"""

    def __init__(self, filename):
        """
        初始化系统，加载学生信息
        参数:
            filename: 学生名单文件路径
        """
        self.students = []  # 存储学生对象列表
        self.exam_arrangement = []  # 存储考场安排 [(座位号, 学生对象), ...]
        self.load_students(filename)

    def load_students(self, filename):
        """
        从文件读取学生信息
        参数:
            filename: 文件名
        """
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                lines = file.readlines()

                # 跳过表头（第一行）
                for line in lines[1:]:
                    # 去除空白字符并按制表符分割
                    parts = line.strip().split('\t')
                    if len(parts) >= 5:
                        # 序号,姓名,性别,班级,学号,学院
                        student = Student(
                            sid=parts[4],  # 学号
                            name=parts[1],  # 姓名
                            gender=parts[2],  # 性别
                            class_num=parts[3],  # 班级
                            college=parts[5]  # 学院
                        )
                        self.students.append(student)
            print(f"成功加载 {len(self.students)} 名学生信息")
        except FileNotFoundError:
            print(f"错误：找不到文件 {filename}")
        except Exception as e:
            print(f"读取文件时发生错误：{e}")

    def find_student(self):
        """
        根据学号查询学生信息
        """
        sid = input("请输入要查询的学号：")

        for student in self.students:
            if student.sid == sid:
                print("\n查询结果：")
                print(student.get_info())
                return

        print("未找到该学号对应的学生，请检查输入是否正确。")

    def random_roll_call(self):
        """
        随机点名功能
        用户输入点名数量，返回不重复的随机学生名单
        """
        if not self.students:
            print("暂无学生信息")
            return

        total = len(self.students)

        try:
            num = input(f"请输入需要点名的学生数量（1-{total}）：")
            num = int(num)

            # 异常处理：人数小于等于0
            if num <= 0:
                print("点名人数必须大于0，请重新输入。")
                return

            # 异常处理：人数超过总人数
            if num > total:
                print(f"点名人数不能超过学生总人数（{total}人），请重新输入。")
                return

            # 随机抽取不重复的学生
            selected = random.sample(self.students, num)

            print("\n本次随机点名结果：")
            for i, student in enumerate(selected, 1):
                print(f"{i}.{student.name} {student.sid}")

        except ValueError:
            print("输入无效，请输入数字。")

    def generate_exam_arrangement(self):
        """
        生成考场安排表
        随机打乱学生顺序，分配考场座位号
        """
        if not self.students:
            print("暂无学生信息")
            return

        # 复制学生列表并随机打乱顺序
        shuffled_students = self.students.copy()
        random.shuffle(shuffled_students)

        # 生成考场安排，座位号从1开始
        self.exam_arrangement = []
        for seat_num, student in enumerate(shuffled_students, 1):
            self.exam_arrangement.append((seat_num, student))

        # 写入文件
        try:
            with open("考场安排表.txt", 'w', encoding='utf-8') as file:
                for seat_num, student in self.exam_arrangement:
                    file.write(f"{seat_num},{student.name},{student.sid}\n")
            print("考场安排表已生成：考场安排表.txt")
        except Exception as e:
            print(f"生成考场安排表时发生错误：{e}")

    def generate_admission_tickets(self):
        """
        生成准考证文件
        为每名学生创建独立的准考证文件，存放在"准考证"文件夹中
        """
        if not self.exam_arrangement:
            print("请先生成考场安排表（功能3）")
            return

        # 创建准考证文件夹（如果已存在则忽略错误）
        folder_name = "准考证"
        try:
            if not os.path.exists(folder_name):
                os.makedirs(folder_name)
            else:
                # 如果文件夹已存在，清空其中的文件
                for file in os.listdir(folder_name):
                    file_path = os.path.join(folder_name, file)
                    if os.path.isfile(file_path):
                        os.remove(file_path)
        except Exception as e:
            print(f"创建文件夹时发生错误：{e}")
            return

        # 为每名学生生成准考证文件
        try:
            for seat_num, student in self.exam_arrangement:
                # 文件名格式：座位号.txt，例如 01.txt
                filename = os.path.join(folder_name, f"{seat_num:02d}.txt")
                with open(filename, 'w', encoding='utf-8') as file:
                    file.write(f"考场座位号:{seat_num}\n")
                    file.write(f"姓名:{student.name}\n")
                    file.write(f"学号:{student.sid}\n")
            print(f"准考证文件已生成，共 {len(self.exam_arrangement)} 个文件，存放在 '{folder_name}' 文件夹中")
        except Exception as e:
            print(f"生成准考证文件时发生错误：{e}")

    def run(self):
        """
        系统主菜单运行函数
        显示菜单并处理用户输入
        """
        while True:
            print("\n" + "=" * 35)
            print("===== 学生信息与考场管理系统 =====")
            print("=" * 35)
            print("1. 查询学生信息")
            print("2. 随机点名")
            print("3. 生成考场安排表")
            print("4. 生成准考证文件")
            print("-" * 35)
            print("0. 退出系统")
            print("=" * 35)

            choice = input("请输入功能编号：")

            if choice == '0':
                print("感谢使用，再见！")
                break
            elif choice == '1':
                self.find_student()
            elif choice == '2':
                self.random_roll_call()
            elif choice == '3':
                self.generate_exam_arrangement()
            elif choice == '4':
                self.generate_admission_tickets()
            else:
                print("功能编号不存在，请正确输入功能编号（0~4）：")