# # case 1 json编码
# import json

# print(json.dumps(['foo', {'bar': ('baz', None, 1.0, 2)}]))
# print(json.dumps("\foo\bar"))
# print(json.dumps('\u1234'))
# print(json.dumps({"c": 0, "b": 1, "d":2}, sort_keys=True))

# # case 2 美化输出
# import json

# data = json.dumps([1, 2, 3, {'4': 5, 'd': 9}], sort_keys=True, indent=4)
# data1 = json.dumps({'a': 1, 'b': 2, 'c': 3, 'd': 9}, indent=4)
# print(data)
# print(data1)

# import json

# data = [ { 'a' : 1, 'b' : 2, 'c' : 3, 'd' : 4, 'e' : 5 } ]

# data2 = json.dumps({'a': 'Runoob', 'b': 7}, sort_keys=True, indent=4, separators=(',', ': '))
# print(data2)

# # case 3 json解码
# import json

# jsonData = '{"a":1,"b":2,"c":3,"d":4,"e":5}';

# text = json.loads(jsonData)
# print(text)

# # case 4 Json文件简单功能手撕
# def read_json_value(self, file_path, key):
#     with open(file_path, 'r') as f:
#         data = json.load(f)
#     return data.get(key)

# def update_json_value(self, file_path, key, value):
#     with open(file_path, 'f') as f:
#         data = json.load(f)
#     data[key] = value
#     with open(file_path, 'w') as f:
#         json.dump(data, f)







