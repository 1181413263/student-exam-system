# main.py
# 学生信息管理系统 - 程序入口

from exam_system import ExamSys


def main():
    """
    主函数：程序执行入口
    """
    # 学生名单文件名
    filename = "人工智能编程语言学生名单.txt"

    # 创建考试系统实例
    system = ExamSys(filename)

    # 启动系统菜单
    system.run()


if __name__ == "__main__":
    main()