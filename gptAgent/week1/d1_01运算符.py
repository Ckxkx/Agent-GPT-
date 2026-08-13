# case1 将华氏温度转换为摄氏度
f = float(input("请输入华氏温度："))
c = (f - 32) / 1.8 
print(f"华氏温度:{f:.1f} = 摄氏温度:{c:.1f}")


# case2 计算圆的面积和周长
import math

r = float(input("请输入圆的半径："))
s = math.pi * r ** 2 
c = 2 * math.pi * r
print(f"圆的面积为：{s = :.2f}\n圆的周长为：{c = :.2f}")


# case 3 判断闰年
year = int(input("请输入一个整数年份："))

def is_run_year(a: int) -> bool:
    if a % 4 == 0 and a % 100 != 0 or a % 400 == 0 :
        return True
    return False 

f = is_run_year(year)
# Python 中没有三目运算符
print(f"{year}是闰年" if f else f"{year}不是闰年")













