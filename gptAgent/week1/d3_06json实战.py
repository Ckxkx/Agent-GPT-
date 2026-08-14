# # case 1实战
# import json
# import os

# class JsonConfigManager():

#     def read_json_value(self, file_path, key):
#         """ 读文件中的内容 """
#         try:
#             with open(file_path, 'r', encoding='utf-8') as f:
#                 data = json.load(f)
#             return data.get(key)
#         except (FileNotFoundError, json.JSONDecodeError) as err:
#             print("文件格式错误或不存在！")
#             return None

#     def update_json_value(self, file_path, key, value):
#         """ 更新文件中的内容 """
#         try:
#             with open(file_path, 'r', encoding='utf-8') as f:
#                 data = json.load(f)
#             data[key] = value
#             with open(file_path, 'w', encoding='utf-8') as f:
#                 json.dump(data, f, indent=4, ensure_ascii=False)
#         except (FileNotFoundError, json.JSONDecodeError) as err:
#             print("文件格式错误或不存在！")
#             return None

# if __name__ == '__main__':
#     # 1.创建示例
#     jcm = JsonConfigManager()

#     # 2.定义文件路径
#     file_path = os.path.join('example.json')

#     # 3.读取原始数据
#     old_value = jcm.read_json_value(file_path, "name")
#     print(f"原始值: {old_value}")

#     # 4.更改原始数据
#     jcm.update_json_value(file_path, "name", "huichen")

#     # 5.读取最终数据
#     new_value = jcm.read_json_value(file_path, "name")
#     print(f"更新后: {new_value}")


# case 2 实战健壮版代码
import json
import os

class JsonConfigManager():

    def read_json_value(self, file_path, key):
        """ 读文件中的内容 """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get(key, None)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"读取JSON失败: {e}")
            return None

    def update_json_value(self, file_path, key, value):
        """ 更新文件中的内容 """
        try:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    temp_data = json.load(f)
            except (FileNotFoundError, json.JSONDecodeError) as e:
                temp_data = {}
                print(f'文件{file_path}不存在或格式错误，将创建新文件')

            # 更新指定键的值
            temp_data[key] = value

            # 写回json文件
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(temp_data, f, indent=4, ensure_ascii=False)
                print(f"已更新 {file_path} 中的 {key} 为 {value}")

            return True
        except Exception as e:
            print(f"更新JSON失败: {e}")
            return False


if __name__ == '__main__':
    # 1.创建示例
    jcm = JsonConfigManager()

    # 2.定义文件路径
    file_path = os.path.join('example.json')

    # 3.读取原始数据
    old_value = jcm.read_json_value(file_path, "name")
    print(f"原始值: {old_value}")

    # 4.更改原始数据
    jcm.update_json_value(file_path, "name", "huichen")

    # 5.读取最终数据
    new_value = jcm.read_json_value(file_path, "name")
    print(f"更新后: {new_value}")

















