# default_user = [{'id': 1, 'name': 'Alex', 'age': 22}]
#
# class Users:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#
#     def new_id(self):
#         return default_user[-1]['id'] + 1 if default_user  else 1
#
#     def write_users(self):
#         return  self.name, self.age
#
# user1 = Users('Alex', 22)
#
# print(user1.new_id())
#
#
#


default_user = [{'id': 1, 'name': 'Alex', 'age': 22, 'gender': 'M'},{'id': 2, 'name': 'Al', 'age': 21, 'gender': 'M'}]
default_user.remove({'id': 2, 'name': 'Al', 'age': 21, 'gender': 'M'})
print(default_user)