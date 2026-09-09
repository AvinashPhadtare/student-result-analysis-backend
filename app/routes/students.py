from fastapi import APIRouter, HTTPException

from app.database.connection import get_students
from app.services import student_service as stud

router = APIRouter()


@router.get("/")
def list_students():
    data = get_students()
    return stud.get_percentage(data).to_dict(orient="records")


@router.get("/topper")
def topper():
    data = get_students()
    return stud.get_topper(data).to_dict(orient="records")[0]


@router.get("/top5")
def top_5():
    data = get_students()
    return stud.get_top_5(data).to_dict(orient="records")


@router.get("/last5")
def last_5():
    data = get_students()
    return stud.get_last_5(data).to_dict(orient="records")


@router.get("/{roll_no}")
def student_details(roll_no: int):
    data = get_students()
    result = stud.get_student_details(data, roll_no)

    if result.empty:
        raise HTTPException(status_code=404, detail=f"No student with roll_no {roll_no}")

    return result.to_dict(orient="records")[0]