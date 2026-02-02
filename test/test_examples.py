# import pytest 
# from .sehaj import tempp , add , UserManager , DataBase
# def test_temp():
#     assert tempp(25) == "hot"

# def test_add():
#     assert add(2,3) == 5 , "2 + 3 should be 5"
#     assert add(0,0) == 0, "0 and 0 should be 0"
#     assert add(-1 , 3) == 2 , "-1 and 3 should be 2"


# # def test_equal_or_not_equal():
# #     assert 3 == 3
# #     assert 3!=34

# # def test_is_isntance():
# #     assert isinstance("this is a string" , str)
# #     assert not isinstance("sehaj" , int)

# # def test_boolean():
# #     valid = True
# #     assert valid is True
# #     assert ("hello" == "world") is False

# # def test_type():
# #     assert type("hello" is str)
# #     assert type("sehsj" is not int)

# # def test_greater():
# #     assert 7>3
# #     assert 4<8

# # def test_list():
# #     num = [1,2,3,4,5]
# #     anyy = [False,False]
# #     assert 1 in num
# #     assert 7 not in num
# #     assert all(num)
# #     assert not any(anyy)

# # class Student():
# #     def __init__(self , first_name:str , last_name:str , major:str , years :int):
# #         self.first_name = first_name
# #         self.last_name = last_name
# #         self.major = major
# #         self.years = years

# # @pytest.fixture()
# # def default_employee():
# #     return Student("sehaj" , "singh" , "computer" , 3)

# # def test_person_ini(default_employee):
   
# #     assert default_employee.first_name == "sehaj" , "firt name is sehaj"
# #     assert default_employee.last_name == "singh" , "last name is singh"
# #     assert default_employee.major == "computer" , "major in computer science"
# #     assert default_employee.years == 3
# @pytest.fixture
# def user_manager():
#     return UserManager()

# def test_add(user_manager):
#     assert user_manager.add_user("sehaj" , "sehaj@gmail.com") == True
#     assert user_manager.get_user("sehaj") == "sehaj@gmail.com"

# def duplicate(user_manager):
#     assert user_manager.add_user("sehaj" , "sehaj@gmail.com")
#     with pytest.raises(ValueError,match = "User already exists"):
#         user_manager.add_user("sehaj" , "sehaj234@gmail.com")
# @pytest.fixture
# def db():
#     database = DataBase()
#     yield database
#     database.data.clear()

# def test_add(db):
#     assert db.add_data(1 , "sehaj") == True
#     assert db.get_data(1) == db.data.get(1)

# def test_dup(db):
#     db.add_data(1 , "Alice")
#     with pytest.raises(ValueError):
#         db.add_data(1 , "Sehaj")

# def test_del(db):
#     db.add_data(1 , "sehaj")
#     db.delete_data(1) 
#     assert db.get_data(1) is None