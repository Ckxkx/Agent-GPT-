# case1 list 创建
person = {
    'name': 'huichen',
    'age': 20,
    'height': 177,
    'weight': 58,
    'addr': '云南省曲靖市师宗县彩云镇'
}
print(person)

person1 = dict(name='黄姝萌', age=20, height=165, weight=53, addr='福建省厦门市同安区')
print(person1)

# zip 压缩并创建匹配
items1 = dict(zip('ABCDE', '12345'))
print(items1)

items2 = {x: x ** 3 for x in range(1, 8)}
print(items2)

# case 2 遍历
person = {
    'name': '王大锤',
    'age': 55,
    'height': 168,
    'weight': 60,
    'addr': '成都市武侯区科华北路62号1栋101'
}
print(len(person))  # 5
for key in person:
    print(key)

# case3 键的类型只能用不可变类型，值的类型都可以
person = {
    'name': '王大锤',
    'age': 55,
    'height': 168,
    'weight': 60,
    'addr': ['成都市武侯区科华北路62号1栋101', '北京市西城区百万庄大街1号'],
    'car': {
        'brand': 'BMW X7',
        'maxSpeed': '250',
        'length': 5170,
        'width': 2000,
        'height': 1835,
        'displacement': 3.0
    }
}
print(person)

# case 4运算
person = {'name': '王大锤', 'age': 55, 'height': 168, 'weight': 60, 'addr': '成都市武侯区科华北路62号1栋101'}

print('name' in person)

print(person['name'])
person['height'] = 200
print(person['height'])

for key in person:
    print(f'{key}:\t{person[key]}')

# case 5字典的方法
person = {'name': '王大锤', 'age': 25, 'height': 178, 'addr': '成都市武侯区科华北路62号1栋101'}
print(person.get('name'))
print(person.get('addr'))
# 不返回异常，返回 None 或者 指定值
print(person.get('sex'))        # None
print(person.get('sex', True))  # True

print(person.keys())
print(person.values())
print(person.items())

# update 合并操作
person1 = {'name': '王大锤', 'age': 55, 'height': 178}
person2 = {'age': 25, 'addr': '成都市武侯区科华北路62号1栋101'}
person1.update(person2)
print(person1)  # {'name': '王大锤', 'age': 25, 'height': 178, 'addr': '成都市武侯区科华北路62号1栋101'}

# 新方法 |=  ---->  .update()
person1 = {'name': '王大锤', 'age': 55, 'height': 178}
person2 = {'age': 25, 'addr': '成都市武侯区科华北路62号1栋101'}
person1 |= person2
print(person1)  # {'name': '王大锤', 'age': 25, 'height': 178, 'addr': '成都市武侯区科华北路62号1栋101'}

# case 6 降序统计英文字母出现次数
sentence = str(input("请输入一句话："))
counter = {}

# 出现过+1
for ch in sentence:
    if 'A' <= ch <= 'Z' or 'a' <= ch <= 'z':
        counter[ch] = counter.get(ch, 0) + 1

# 排序
sorted_keys = sorted(counter, key=counter.get, reverse=True)
for key in sorted_keys:
    print(f'{key} 出现了 {counter[key]} 次.')

# case 7 在一个字典中保存了股票的代码和价格，找出股价大于100元的股票并创建一个新的字典。
stocks = {
    'AAPL': 191.88,
    'GOOG': 1186.96,
    'IBM': 149.24,
    'ORCL': 48.44,
    'ACN': 166.89,
    'FB': 208.09,
    'SYMC': 21.29
}
stocks2 = {key: value for key, value in stocks.items() if value > 100}
print(stocks2)


stocks3 = {}
for key, value in stocks.items():
    if value > 100:
        stocks3[key] = value
        
print(stocks3)