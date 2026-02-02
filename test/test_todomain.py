# import json

# from fastapi import status 
# from ..routers.todos import get_db , get_current_user 
# from .utils import *

# app.dependency_overrides[get_db] = getdb_override
# app.dependency_overrides[get_current_user] = overide_get_current_user


# # We create a separate database for testing.
# # We don’t want tests to use the production DB.
# # Since get_db opens a session to the production DB,
# # we override it with a new function that opens a session to the test DB.
# #and get_current_user checks for authorizaion of the user but we bypass that thing andpass fake user as our sole purpose is testing the todo endpoints using this test dsatabaase





# def test_readall_authenticated(test_todo: Todos):
#     response = client.get("/todo/get_all_tasks")   #final_path = router.prefix + route.path
#     assert response.status_code == status.HTTP_200_OK
#     assert response.json() == [{"id":1,"title" : "hlo","description" : "hlo testing" , "priority" : 1 , "complete" : False , "owner_id" : 3}]


# def test_specific_user(test_todo):
#     response = client.get("/todo/1")
#     assert response.status_code == status.HTTP_200_OK
#     assert response.json() == {"id":1,"title" : "hlo","description" : "hlo testing" , "priority" : 1 , "complete" : False , "owner_id" : 3}

# def test_specific_user_not_found(test_todo):
#     response = client.get("/todo/999")
#     assert response.status_code == status.HTTP_404_NOT_FOUND
#     assert response.json() == {"detail":"No todos found man"}

# #for when update runs successfully
# def test_update(test_todo):
#     updated_data = {
#         "title" : "i am a updated data",
#         "description" : "abe nikal lodu",
#         "priority" : 4, 
#         "complete" : True,
#     }
#     response = client.put("/todo/update/1" , json = updated_data)
#     data = response.json()   #This converts the json to a dict so that we cana match
#     assert response.status_code == status.HTTP_200_OK
#     assert data.get("title") == updated_data.get("title")
#     assert data.get("description") == updated_data.get("description")
#     assert data.get("priority") == updated_data.get("priority")
#     assert data.get("complete") == updated_data.get("complete")
#     # assert response.priority == updated_data.get("priority") 
#     # 
# def test_update_user_notfound(test_todo):
#     updated_data = {
#         "title" : "i am a updated data",
#         "description" : "abe nikal lodu",
#         "priority" : 4, 
#         "complete" : True,
#     }
#     response = client.put("/todo/update/999" , json = updated_data)
#     data = response.json()   #This converts the json to a dict so that we cana match
#     assert response.status_code == status.HTTP_404_NOT_FOUND
#     assert response.json() == {"detail":"No todos found"}
#      # assert response.priority == updated_data.get("priority")        

# # def test_create_user():
# #     request_data = {
# #         "title" : "oye man",
# #         "description": "you will only be happy if you work thats it",
# #         "priority": 2,
# #         "complete" : True
# #     }
# #     response = client.post("/todo/create_todo/" , json = request_data)
# #     assert response.status_code == status.HTTP_200_OK
# #     db = TestSessionLocal()
# #     model = db.query(Todos).filter(Todos.id == 1).first()
# #     assert model.title == request_data.get("title")  

# def test_delete_user(test_todo):
#     response = client.delete("/todo/delete_todo/?id=1")     # as id is a query paramater so wehav to pass like this man
#     assert response.status_code == status.HTTP_204_NO_CONTENT
#     db = TestSessionLocal()
#     models = db.query(Todos).filter(Todos.id == 1).first()
#     assert models is None 

# def test_delete_user(test_todo):
#     response = client.delete("/todo/delete_todo/?id=222")     # as id is a query paramater so wehav to pass like this man
#     assert response.status_code == status.HTTP_404_NOT_FOUND
#     db = TestSessionLocal()
#     assert response.json() == {"detail":"No todo found man... fuck!!"}

