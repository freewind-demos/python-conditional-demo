# Python 条件语句

score = 85

# if-elif-else
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"分数 {score} 对应等级: {grade}")

# 三元运算符
status = "adult" if age >= 18 else "minor"
age = 20
status = "adult" if age >= 18 else "minor"
print(f"年龄 {age}: {status}")

# 逻辑运算符
x = 5
if x > 0 and x < 10:
    print("x 在 0 和 10 之间")

# match 语句 (Python 3.10+)
def http_status(status):
    match status:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500:
            return "Server Error"
        case _:
            return "Unknown"

print(f"404: {http_status(404)}")
