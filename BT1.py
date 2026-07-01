from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

 
app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class CoursrsSchema(BaseModel):
    code : str = Field(..., min_length=1, description="Không được để trống") 
    name : str = Field(..., min_length=1,description="Tên không được để trống")
    duration : int = Field(..., gt= 0, description="Phải là số lớn hơn 0")
    fee : int = Field(..., gt=0, description="Phải là số dương và lớn hơn 0")
@app.get("/",tags=["Cousers"])
def root():
    return {
        "message" : "Test"
    }
    
@app.get("/cousers",tags=["Cousers"])
def get_detail_cousers(courses_id : int):from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Optional, List

app = FastAPI(title="Course Management API")

# 1. Dữ liệu mẫu (In-memory database)
courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

# 2. Pydantic Schema để Validate dữ liệu đầu vào
class CourseCreate(BaseModel):
    code: str = Field(..., min_length=1, description="Mã khóa học không được trùng")
    name: str = Field(..., min_length=1, description="Tên khóa học không được rỗng")
    duration: int = Field(..., gt=0, description="Thời lượng phải lớn hơn 0")
    fee: int = Field(..., ge=0, description="Học phí phải lớn hơn hoặc bằng 0")

class CourseUpdate(BaseModel):
    code: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    duration: int = Field(..., gt=0)
    fee: int = Field(..., ge=0)


# 3. Các Endpoints API

# [GET] Lấy danh sách khóa học + Tìm kiếm & Lọc
@app.get("/courses", response_model=List[dict])
def get_courses(
    keyword: Optional[str] = Query(None, description="Tìm theo name hoặc code"),
    min_fee: Optional[int] = Query(None, description="Học phí từ mức này trở lên"),
    max_fee: Optional[int] = Query(None, description="Học phí nhỏ hơn hoặc bằng mức này")
):
    filtered_courses = courses
    
    # Lọc theo keyword (không phân biệt chữ hoa chữ thường)
    if keyword:
        keyword_lower = keyword.lower()
        filtered_courses = [
            c for c in filtered_courses 
            if keyword_lower in c["name"].lower() or keyword_lower in c["code"].lower()
        ]
        
    # Lọc theo min_fee
    if min_fee is not None:
        filtered_courses = [c for c in filtered_courses if c["fee"] >= min_fee]
        
    # Lọc theo max_fee
    if max_fee is not None:
        filtered_courses = [c for c in filtered_courses if c["fee"] <= max_fee]
        
    return filtered_courses


# [GET] Lấy chi tiết khóa học theo ID
@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course
    raise HTTPException(status_code=404, detail="Course not found")


# [POST] Thêm khóa học mới
@app.post("/courses", status_code=201)
def create_course(course_data: CourseCreate):
    # Kiểm tra trùng code
    for course in courses:
        if course["code"].lower() == course_data.code.lower():
            raise HTTPException(status_code=400, detail="Course code already exists")
            
    # Tự động tăng ID
    new_id = max([c["id"] for c in courses]) + 1 if courses else 1
    
    new_course = {
        "id": new_id,
        "code": course_data.code,
        "name": course_data.name,
        "duration": course_data.duration,
        "fee": course_data.fee
    }
    courses.append(new_course)
    return new_course


# [PUT] Cập nhật khóa học
@app.put("/courses/{course_id}")
def update_course(course_id: int, course_data: CourseUpdate):
    target_course = None
    for course in courses:
        if course["id"] == course_id:
            target_course = course
            break
            
    if not target_course:
        raise HTTPException(status_code=404, detail="Course not found")
        
    # Kiểm tra trùng code với các khóa học KHÁC khóa học đang sửa
    for course in courses:
        if course["id"] != course_id and course["code"].lower() == course_data.code.lower():
            raise HTTPException(status_code=400, detail="Course code already exists")
            
    # Tiến hành cập nhật
    target_course["code"] = course_data.code
    target_course["name"] = course_data.name
    target_course["duration"] = course_data.duration
    target_course["fee"] = course_data.fee
    
    return target_course


# [DELETE] Xóa khóa học
@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            deleted_course = courses.pop(index)
            return {"message": f"Deleted course {deleted_course['code']} successfully"}
            
    raise HTTPException(status_code=404, detail="Course not found")
    if not courses:
        raise HTTPException(
            status_code=404,
            detail="Chưa có dữ liệu"
        )
    for course in courses:
        if courses_id == course.get("id"):
            return course
    raise HTTPException(
        status_code= 404,
        detail= "Không tìm thấy id"
    )        

@app.post("/cousers",status_code=status.HTTP_201_CREATED,tags=["Cousers"])
def create_cousers(course_data : CoursrsSchema):
    for c in courses:
        if c.get("code").upper() == course_data.code:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail= "Đã tồn tại"
            )
    next_code = max(c.get("id") for c in courses) + 1 if courses else 1 
    new_cou = {
        "id" : next_code,
        "code" : course_data.code.upper(),
        "name" : course_data.name,
        "duration" : course_data.duration,
        "fee" : course_data.fee
    }
    courses.append(new_cou)
    return{
        "message" : "Thêm thành công",
        "data" : new_cou
    }
    
@app.put("/cousers/{cousers_id}")
def update_cousers(courses_id : int, cousers_data : CoursrsSchema):
    if not courses:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hiện chưa có danh sách"
        )
    for c in courses:
        if c.get("id") == courses_id:
    