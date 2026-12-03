# -*- coding: utf-8 -*-
"""
Python 常用语句速查（可直接运行）
--------------------------------
运行：python python_basics.py
要求：Python 3.8+，只用标准库
说明：每节用注释标出，可单独复制使用；input() 需要交互，只给注释示例。
"""

import json
import os
import random
import re
from collections import Counter
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime
from functools import wraps
from pathlib import Path


def section(title):
    """打印小节标题"""
    print("\n" + "=" * 46)
    print(title)
    print("=" * 46)


# ============================================================
# 1. 变量与基本数据类型
# ============================================================
section("1. 变量与基本数据类型")

name = "张三"        # str   字符串
age = 18             # int   整数
height = 1.75        # float 浮点数
is_student = True    # bool  布尔值
nothing = None       # NoneType 空值

print(type(name), type(age), type(height), type(is_student), type(nothing))

a, b = 1, 2          # 多重赋值
a, b = b, a          # 交换两个变量
print("a =", a, "b =", b)

# 类型转换
print(int("12"), float("3.14"), str(100), bool(0), bool("abc"))


# ============================================================
# 2. 输入输出与格式化
# ============================================================
section("2. 输入输出与格式化")

# user_input = input("请输入内容：")   # 交互输入，返回值一定是 str
print(f"我叫{name}，今年{age}岁，身高{height}米")     # f-string（推荐）
print("我叫{}，今年{}岁".format(name, age))          # str.format
print("我叫%s，今年%d岁" % (name, age))              # % 格式化（旧写法）
print("a", "b", "c", sep="-", end="!\n")             # sep 分隔符 / end 结尾符
print(f"{3.14159:.2f}  {42:>6}  {'x':*^9}")          # 小数位 / 右对齐 / 填充居中


# ============================================================
# 3. 运算符
# ============================================================
section("3. 运算符")

print(7 + 3, 7 - 3, 7 * 3, 7 / 3)   # / 的结果总是 float
print(7 // 3, 7 % 3, 7 ** 3)        # 整除、取余、幂
print(1 < 2, 3 >= 3, "a" == "a", 1 != 2)
print(True and False, True or False, not True)
print(5 > 3 > 1)                    # 链式比较


# ============================================================
# 4. 条件判断
# ============================================================
section("4. 条件判断")

score = 85
if score >= 90:
    level = "优秀"
elif score >= 60:
    level = "及格"
else:
    level = "不及格"
print("成绩等级：", level)

level2 = "成年" if age >= 18 else "未成年"     # 三元表达式
print("年龄状态：", level2)

if not name:                                   # 空值判断的惯用写法
    print("名字为空")
elif isinstance(age, int) and age > 0:
    print("年龄合法")


# ============================================================
# 5. 循环
# ============================================================
section("5. 循环")

for i in range(1, 6):          # 1,2,3,4,5
    print(i, end=" ")
print()

for i in range(0, 10, 2):      # 步长为 2
    print(i, end=" ")
print()

n = 0
while n < 3:
    n += 1
print("while 结束，n =", n)

for i in range(10):
    if i == 3:
        continue               # 跳过本次
    if i == 6:
        break                  # 结束循环
    print(i, end=" ")
print()

for i in range(3):
    pass
else:
    print("for-else：循环没有被 break 打断时执行")

for idx, ch in enumerate("abc", start=1):      # 同时拿下标和值
    print(idx, ch)

for x, y in zip([1, 2, 3], ["a", "b", "c"]):   # 并行遍历
    print(x, y)


# ============================================================
# 6. 列表与元组
# ============================================================
section("6. 列表与元组")

nums = [3, 1, 4, 1, 5]
nums.append(9)          # 末尾追加
nums.insert(0, 0)       # 指定位置插入
nums.remove(1)          # 删除第一个 1
last = nums.pop()       # 弹出末尾元素
print(nums, last)

nums.sort()                     # 原地升序
print(nums)
nums.sort(reverse=True)         # 原地降序
print(nums, len(nums), sum(nums), max(nums), min(nums))

print(nums[0], nums[-1], nums[1:3], nums[::-1])   # 索引 / 切片 / 反转

point = (10, 20)        # 元组：不可变
x, y = point            # 解包
print(x, y)

single = (5,)           # 单元素元组必须有逗号


# ============================================================
# 7. 字典与集合
# ============================================================
section("7. 字典与集合")

person = {"name": "张三", "age": 18}
person["city"] = "杭州"                              # 新增/修改
print(person["name"], person.get("job", "未知"))     # get 带默认值，避免 KeyError

for k, v in person.items():      # 遍历键值对
    print(k, "=", v)

person.pop("city")               # 删除键
print("name" in person, len(person))   # 是否存在 / 长度

tags = {"python", "java", "python"}    # 集合自动去重
tags.add("go")
tags.discard("java")
print(tags, "python" in tags)

a_set, b_set = {1, 2, 3}, {2, 3, 4}
print(a_set & b_set, a_set | b_set, a_set - b_set)   # 交、并、差


# ============================================================
# 8. 推导式
# ============================================================
section("8. 推导式")

squares = [i * i for i in range(6)]
evens = [i for i in range(10) if i % 2 == 0]
print(squares, evens)

matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(matrix)

square_map = {i: i * i for i in range(5)}          # 字典推导式
unique_len = {len(w) for w in ["a", "bb", "cc"]}   # 集合推导式
print(square_map, unique_len)

gen = (i * 2 for i in range(3))                    # 生成器表达式（惰性求值）
print(list(gen))


# ============================================================
# 9. 函数
# ============================================================
section("9. 函数")


def greet(user, greeting="你好"):
    """带默认参数的函数"""
    return f"{greeting}，{user}！"


def total(*args, **kwargs):
    """*args 收集位置参数，**kwargs 收集关键字参数"""
    print("args =", args, "kwargs =", kwargs)
    return sum(args)


def min_max(items):
    """返回多个值（本质是元组）"""
    return min(items), max(items)


print(greet("张三"))
print(greet("李四", greeting="早上好"))
print(total(1, 2, 3, debug=True))

low, high = min_max([3, 1, 4])
print(low, high)

double = lambda x: x * 2        # 匿名函数（简单场景用）
print(double(21), (lambda p, q: p + q)(1, 2))


def add(p: int, q: int) -> int:   # 类型注解：只是提示，不做强制检查
    return p + q


print(add(1, 2))


# ============================================================
# 10. 类
# ============================================================
section("10. 类")


class Animal:
    """父类"""

    kind = "动物"               # 类属性

    def __init__(self, name):
        self.name = name        # 实例属性

    def speak(self):
        return "..."


class Dog(Animal):
    """子类：继承 + 重写"""

    def __init__(self, name, age):
        super().__init__(name)  # 调用父类构造
        self.age = age

    def speak(self):
        return f"{self.name}：汪汪"

    def __str__(self):
        return f"Dog({self.name}, {self.age})"


dog = Dog("旺财", 3)
print(dog.speak(), dog.kind, str(dog))     # 方法 / 类属性 / __str__
print(isinstance(dog, Animal), issubclass(Dog, Animal))


class Temperature:
    """@property：把方法当属性用"""

    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32


print(Temperature(25).fahrenheit)


@dataclass
class Point:
    """dataclass：自动生成 __init__ / __repr__"""

    x: int
    y: int


print(Point(1, 2))


# ============================================================
# 11. 异常处理
# ============================================================
section("11. 异常处理")

try:
    result = 10 / 0
except ZeroDivisionError as e:
    print("捕获到除零错误：", e)
except (TypeError, ValueError) as e:
    print("类型或值错误：", e)
else:
    print("没有异常时执行")
finally:
    print("无论是否异常都会执行")


def check_age(value):
    if value < 0:
        raise ValueError("年龄不能为负数")     # 主动抛出
    return value


try:
    check_age(-1)
except ValueError as e:
    print("校验失败：", e)


class MyError(Exception):
    """自定义异常"""


try:
    raise MyError("自定义异常信息")
except MyError as e:
    print("捕获自定义异常：", e)


# ============================================================
# 12. 文件读写与 JSON
# ============================================================
section("12. 文件读写与 JSON")

demo_path = Path("demo.txt")
try:
    with open(demo_path, "w", encoding="utf-8") as f:   # with 自动关闭文件
        f.write("第一行\n第二行\n")

    with open(demo_path, "r", encoding="utf-8") as f:
        for line in f:
            print("读到：", line.strip())

    data = {"name": "张三", "tags": ["python", "git"]}
    text = json.dumps(data, ensure_ascii=False, indent=2)   # 对象 -> 字符串
    print(text)

    obj = json.loads(text)                                   # 字符串 -> 对象
    print(obj["tags"])

    with open("demo.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)     # 直接写文件
    with open("demo.json", "r", encoding="utf-8") as f:
        print(json.load(f))
finally:
    for p in ("demo.txt", "demo.json"):
        if os.path.exists(p):
            os.remove(p)


# ============================================================
# 13. 模块与入口
# ============================================================
section("13. 模块与入口")

# import math
# from math import sqrt, pi
# import numpy as np            # 第三方库需先 pip install numpy
# from my_module import func

if __name__ == "__main__":
    print("只有直接运行本文件时才会执行这里；被 import 时不会")


# ============================================================
# 14. 常用内置函数
# ============================================================
section("14. 常用内置函数")

print(len([1, 2]), sum([1, 2, 3]), max(1, 5, 3), min([4, 2, 8]))
print(abs(-7), round(3.14159, 2), divmod(7, 3))

print(sorted([3, 1, 2]))                                  # 返回新列表
print(sorted(["bbb", "a", "cc"], key=len, reverse=True))  # 按长度排序
print(list(reversed([1, 2, 3])))

nums2 = [1, 2, 3, 4]
print(list(map(lambda v: v * 2, nums2)))                  # 映射
print(list(filter(lambda v: v % 2 == 0, nums2)))          # 过滤
print(any([0, 0, 1]), all([1, 1, 0]))                     # 任一 / 全部
print(list(zip("ab", [1, 2])))
print(isinstance(3, int), type(3) is int)


# ============================================================
# 15. 字符串常用方法
# ============================================================
section("15. 字符串常用方法")

s = "  Hello, Python World  "
print(s.strip())                    # 去两端空白
print(s.strip().lower())            # 转小写
print(s.strip().upper())            # 转大写
print(s.replace("Python", "Java"))  # 替换
print("a,b,c".split(","))           # 切分
print("-".join(["a", "b", "c"]))    # 拼接
print("hello".startswith("he"), "hello".endswith("lo"))
print("hello".find("ll"), "hello".count("l"))
print("abc123".isdigit(), "abc".isalpha())
print(",".join(str(i) for i in range(3)))

text = """多行字符串
第二行"""
print(text)


# ============================================================
# 16. 常用标准库
# ============================================================
section("16. 常用标准库")

print(random.randint(1, 10))                  # 随机整数
print(random.choice(["石头", "剪刀", "布"]))   # 随机取一个
random.shuffle(nums2)                         # 原地打乱

now = datetime.now()
print(now.strftime("%Y-%m-%d %H:%M:%S"))
print(datetime(2024, 1, 1).strftime("%Y年%m月%d日"))

print(os.getcwd())                            # 当前目录
print(os.path.exists("."), os.path.join("a", "b.txt"))

print(re.findall(r"\d+", "a1b22c333"))        # 提取所有数字
print(re.sub(r"\s+", " ", "a   b   c"))       # 正则替换

print(Counter("hello"))                       # 计数
print(Counter([1, 1, 2, 3]).most_common(1))


# ============================================================
# 17. 装饰器与上下文管理器
# ============================================================
section("17. 装饰器与上下文管理器")


def timer(func):
    """装饰器：不改动原函数的前提下增加功能"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"开始执行 {func.__name__}")
        result = func(*args, **kwargs)
        print(f"执行结束 {func.__name__}")
        return result

    return wrapper


@timer
def say_hi(person_name):
    print("hi,", person_name)


say_hi("张三")


@contextmanager
def open_tag(tag):
    """自定义上下文管理器"""
    print(f"<{tag}>")
    yield
    print(f"</{tag}>")


with open_tag("p"):
    print("正文内容")


print("\n全部示例执行完毕")
