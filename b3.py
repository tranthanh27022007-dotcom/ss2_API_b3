"""  
Input:
- Danh sách students.
- Request GET /students/active.

Output:
- Trả về danh sách sinh viên có status = "active".

Điều kiện xác định sinh viên đang học:
- student["status"] == "active"

Các bước xử lý:
B1: Nhận request GET /students/active.
B2: Duyệt danh sách students.
B3: Lọc các sinh viên có status = "active".
B4: Nếu danh sách rỗng -> trả về message "Không có sinh viên đang học".
B5: Nếu có dữ liệu -> trả về danh sách sinh viên đang học.
"""
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]


@app.get("/students/active")
def get_active_students():

    active_students = []

    for student in students:
        if student["status"] == "active":
            active_students.append(student)

    if len(active_students) == 0:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }