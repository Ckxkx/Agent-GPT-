# case 1 异常处理
file = open('致橡树.txt', 'r', encoding='utf-8')
print(file.read())
file.close()


file = None
try:
    file = open('致橡树.txt', 'r', encoding='utf-8')
    print(file.read())
except FileNotFoundError:
    print("无法打开指定的文件！未找到对应文件！")
except LookupError:
    print("指定了未知编码！")
except UnicodeDecodeError:
    print("读取文件时解码错误！")
finally:
    if file:
        file.close()


# case 2
class InputError(ValueError):
    """自定义异常类型"""
    pass

def fac(num):
    """求阶乘"""
    if num < 0:
        raise InputError('只能计算非负整数的阶乘')
    if num in (0, 1):
        return 1
    return num * fac(num - 1)

flag = True
while flag:
    try:
        num = int(input('n = '))  # 现在在 try 里面了
        print(f'{num}! = {fac(num)}')
        flag = False
    except ValueError as err:  # 捕获输入非数字的情况
        print(f"输入错误：{err}")
    except InputError as err:  # 捕获负数的情况
        print(err)


# case 3 上下文管理语法 --->  不用写 finally，但是不是所有的都可以放在with后面
try:
    with open('致橡树.txt', 'r', encoding='utf-8') as file:
        print(file.read())
except FileNotFoundError:
    print("无法打开指定的文件！未找到对应文件！")
except LookupError:
    print("指定了未知编码！")
except UnicodeDecodeError:
    print("读取文件时解码错误！")






