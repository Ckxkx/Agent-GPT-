# case 1 掷骰子
import random

f1 = 0
f2 = 0
f3 = 0
f4 = 0
f5 = 0 
f6 = 0 

for _ in range(6000):
    face = random.randrange(1, 7)
    if face == 1:
        f1 += 1
    elif face == 2:
        f2 += 1
    elif face == 3:
        f3 += 1
    elif face == 4:
        f4 += 1
    elif face == 5:
        f5 += 1
    else:
        f6 += 1

print(f"1 出现了{f1}次\n2 出现了{f2}次\n3 出现了{f3}次\n4 出现了{f4}次\n5 出现了{f5}次\n6 出现了{f6}次\n")

# case 2 列表和切片的使用
items8 = ['apple', 'waxberry', 'pitaya', 'peach', 'watermelon']
print(items8[0])   # apple
print(items8[2])   # pitaya
print(items8[4])   # watermelon
items8[2] = 'durian'
print(items8)      # ['apple', 'waxberry', 'durian', 'peach', 'watermelon']
print(items8[-5])  # 'apple'
print(items8[-4])  # 'waxberry'
print(items8[-1])  # watermelon
items8[-4] = 'strawberry'
print(items8)      # ['apple', 'strawberry', 'durian', 'peach', 'watermelon']

print(items8[1:3:1])     # ['strawberry', 'durian']
print(items8[0:3:1])     # ['apple', 'strawberry', 'durian']
print(items8[0:5:2])     # ['apple', 'durian', 'watermelon']
print(items8[-4:-2:1])   # ['strawberry', 'durian']
print(items8[-2:-6:-1])  # ['peach', 'durian', 'strawberry', 'apple']

print(items8[1:3])     # ['strawberry', 'durian']
print(items8[:3:1])    # ['apple', 'strawberry', 'durian']
print(items8[::2])     # ['apple', 'durian', 'watermelon']
print(items8[-4:-2])   # ['strawberry', 'durian']
print(items8[-2::-1])  # ['peach', 'durian', 'strawberry', 'apple']

# case 3 列表元素的遍历
languages = ['Python', 'Java', 'Go', 'C++', 'C', 'Kotlin']
for language in languages:
    print(language)


# case 4 掷骰子进阶
import random

cnt = [0] * 6 
# 统计每个数字出现的次数
for index in range(6000):
    f = random.randrange(1, 7)
    cnt[f - 1] += 1
# 打印
for index in range(1, 7):
    print(f"{index}出现了{cnt[index - 1]}次")

# case 5 列表的方法
languages = ['Python', 'Java', 'Go', 'C++', 'C', 'Kotlin', 'Go']
languages.append('c#')
print(languages)

languages.insert(2, 'SQL')
print(languages)

# remove 是删除列表内所有相同 value 
languages.remove('Go')
print(languages)

languages.pop()
print(languages)

temp = languages.pop(2)
print(languages)
print(temp)

del languages[3]
print(languages)

# case 6 列表元素频次和位置
items = ['Python', 'Java', 'Java', 'C++', 'Kotlin', 'Python']
print(items.index('Python'))     # 0
# 从索引位置1开始查找'Python'
print(items.index('Python', 1))  # 5
print(items.count('Python'))     # 2
print(items.count('Kotlin'))     # 1
print(items.count('Swfit'))      # 0
# 从索引位置3开始查找'Java'
print(items.index('Java', 3))    # ValueError: 'Java' is not in list

# case 7 元素sort和reverse
items = ['Python', 'Java', 'C++', 'Kotlin', 'Swift']
items.sort()
print(items)  # ['C++', 'Java', 'Kotlin', 'Python', 'Swift']
items.reverse()
print(items)  # ['Swift', 'Python', 'Kotlin', 'Java', 'C++']

# case 8 列表生成式
items = []
for i in range(1, 100):
    if i % 3 == 0 or i % 5 == 0:
        items.append(i)
print(items)

items = [i for i in range(1, 100) if i % 3 == 0 or i % 5 == 0]
print(items)

# case 9 
nums1 = [23, 43, 29, 10]
nums2 = []

for nums in nums1:
    nums2.append(nums ** 2)

print(nums2)

nums3 = [nums ** 2 for nums in nums1]
print(nums3)

# case 10
nums1 = [90, 39, 30, 8, 10, 100, 56]
nums2 = [num for num in nums1 if num > 50]
print(nums2)

# case 11 嵌套列表
scores = []
for _ in range(5):
    temp = []
    for _ in range(3):
        score = int(input())
        temp.append(score)
    scores.append(temp)

print(scores)

scores = [[int(input()) for _ in range(3)] for _ in range(5)]
print(scores)

# case 12 列表生成式产生随机数
import random

scores = [[random.randrange(1, 101) for _ in range(3)] for _ in range(5)]
print(scores)

# case 13
import random

#左6红
red_balls = list(range(1, 34))
selected_balls = []

for _ in range(6):
    # 随机红色球的索引位置
    index = random.randrange(len(red_balls))
    # 添加到列表
    selected_balls.append(red_balls.pop(index))



# 排序
selected_balls.sort()
# 输出选中的红色球
for ball in selected_balls:
    print(f'\033[031m{ball:0>2d}\033[0m', end=' ')

blue_ball = random.randrange(1, 17)
print(f'\033[034m{blue_ball:0>2d}\033[0m')







