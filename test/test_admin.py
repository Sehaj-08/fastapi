# from fastapi import status
# from .utils import *
# from ..routers.todos import get_db , get_current_user

# app.dependency_overrides[get_db] = getdb_override
# app.dependency_overrides[get_current_user] = overide_get_current_user

# def test_all_todos(test_todo):
#     with engine.connect() as connection:
#         connection.execute(text("DELETE FROM todos;"))
#         connection.commit()

#     response = client.get("/admin/get_all_todos")
#     assert response.status_code == status.HTTP_200_OK
#     assert len(response.json()) == 1

# # not able to unserstand why ths database has 2 rows that is why is len(response(.json())) returning 2 instead of 1 even if we cleaned tha database before this 