# Python 基础：变量定义 + if + for + 场景用法
print("=== 1) 变量定义 (Variables) ===")

# 数字类型
age = 29                # int
height = 1.68           # float
is_parent = False       # bool
nothing = None          # NoneType

# 字符串
name = "Jason"
greeting = f"Hello, {name}! You are {age} years old."

# 容器： 列表（类型）、元组（类型）、字典（类型）
fruits = ["apple", "banana", "cherry"]
point = (3,5)
scores = {"math": 95, "english": 86, "cs": 89}


print(age, height, is_parent, nothing)
print(greeting)
print(f"fruits={fruits}, scores={scores}, point={point}")

print("\n=== 2) if / elif / else 条件判断 ===")
# 基于数值判断
if age < 18:
  print("未成年")
elif 18 <= age < 60:
  print("成年人")
else:
    print("老年人")

# 基于字符串与“真值”判断
s = "python"
if s: #非空字符串为 True
  print(f"'{s}' 是非空字符串")
if 'py' in s:
  print("'py' 在 'python' 中出现了")


# 多条件与逻辑运行
salary = 15000
years = 3
if salary >= 12000 and years >= 3:
  print("满足晋级的基本条件")
else:
  print("不满足晋级条件")

print("\n=== 3) for 循环 (遍历 list / rang / dict) ===")
# 遍历 list
for fruit in fruits:
   print("fruit:", fruit)

# 遍历带下标(推荐 enumerate)
for i, fruit in enumerate(fruits):
  print(f"[{i}] -> {fruit}")

# 遍历 range
print("range(1, 6):", list(range(1, 6)))

total = 0
for i in range(1, 6):
  total += i
print("1..5 累加 =", total)

# 遍历 dict 的键、值、 键值对
print("dict keys:", list(scores.keys()))
print("dict values:", list(scores.values()))
for key, value in scores.items():
    print(f"{key} -> {value}")

print("\n=== 4) break 和 continue 示例 ===")
# 找到以 b 开头的水果
for fruit in fruits:
    if fruit.startswith("b"):
        print(f"找到以 b 开头的水果: {fruit}")
        break

print("\n=== 5) 列表推导式 ===")
# 生成一个包含 1-10 的列表
numbers = [x for x in range(1, 11)]
print("numbers:",numbers)

# 生成一个包含 1-10 的平方的列表
squares = [x**2 for x in range(1, 11)]
print("squares:",squares)

# 生成一个包含 1-10 的平方的列表，但只包含偶数
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print("even_squares:",even_squares)

print("\n=== 6) fizzbuzz (1..20) ===")
for i in range(1, 20):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)