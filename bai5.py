from fastapi import FastAPI
app = FastAPI()
@app.get("/courses")
def get_courses():
    return {"message": "Danh sách khóa học"}
@app.get("/courses/detail")
def get_course_detail():
    return {"message": "Chi tiết khóa học"}
@app.post("/courses")
def create_course():
    return {"message": "Thêm khóa học thành công"}
@app.put("/courses/update")
def update_course():
    return {"message": "Cập nhật khóa học thành công"}
@app.delete("/courses/delete")
def delete_course():
    return {"message": "Xóa khóa học thành công"}
@app.get("/courses/statistics")
def get_course_statistics():
    return {"message": "Thống kê khóa học"}
@app.get("/courses/newest")
def get_newest_courses():
    return {"message": "Danh sách khóa học mới nhất"}
@app.get("/courses/popular")
def get_popular_courses():
    return {"message": "Danh sách khóa học phổ biến"}