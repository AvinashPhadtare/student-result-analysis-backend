from fastapi import APIRouter

from app.database.connection import get_students
from app.services import class_service as cls

router = APIRouter()


@router.get("/average")
def class_average():
    data = get_students()
    return {"class_average": cls.get_class_average(data)}


@router.get("/highest")
def class_highest():
    data = get_students()
    return cls.get_class_highest(data).to_dict(orient="records")[0]


@router.get("/lowest")
def class_lowest():
    data = get_students()
    return cls.get_class_lowest(data).to_dict(orient="records")[0]


@router.get("/pass-fail-count")
def pass_fail_count():
    data = get_students()
    return cls.get_pass_fail_count(data).to_dict(orient="records")[0]


@router.get("/pass-fail-percentage")
def pass_fail_percentage():
    data = get_students()
    return cls.get_class_pass_fail_percentage(data).to_dict(orient="records")[0]


@router.get("/grade-distribution")
def grade_distribution():
    data = get_students()
    return cls.get_grade_distribution(data).to_dict(orient="records")


@router.get("/median")
def class_median():
    data = get_students()
    return {"class_median": cls.get_class_median(data)}


@router.get("/statistics")
def class_statistics():
    data = get_students()
    return cls.get_class_statistics(data).to_dict()