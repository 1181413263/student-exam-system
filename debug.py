# debug.py - 诊断文件读取问题

print("=== 开始诊断 ===\n")

# 1. 检查文件是否存在
import os
filename = "人工智能编程语言学生名单.txt"
if os.path.exists(filename):
    print(f"✓ 文件存在: {filename}")
else:
    print(f"✗ 文件不存在: {filename}")
    print("  请确认文件名是否正确")

# 2. 读取并显示文件原始内容
print("\n=== 文件原始内容 ===")
with open(filename, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    for i, line in enumerate(lines):
        print(f"第{i+1}行: {repr(line)}")  # repr()会显示特殊字符

# 3. 测试分割方式
print("\n=== 测试Tab分割 ===")
with open(filename, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    for i, line in enumerate(lines[1:3]):  # 只测试前2行数据
        parts_tab = line.strip().split('\t')
        print(f"第{i+2}行 Tab分割: {parts_tab}")

print("\n=== 测试空格分割 ===")
with open(filename, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    for i, line in enumerate(lines[1:3]):
        parts_space = line.strip().split()
        print(f"第{i+2}行 空格分割: {parts_space}")

print("\n=== 诊断完成 ===")