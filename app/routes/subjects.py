from fastapi import APIRouter

from app.database.connection import get_students
from app.services import subject_service as sub

router = APIRouter()


@router.get("/average")
def subject_average():
    data = get_students()
    return sub.get_subject_avg(data).to_dict()


@router.get("/topper")
def subject_topper():
    data = get_students()
    return sub.get_subject_topper(data).to_dict(orient="records")


@router.get("/lowest")
def subject_lowest():
    data = get_students()
    return sub.get_sub_lowest(data).to_dict(orient="records")


@router.get("/median")
def subject_median():
    data = get_students()
    return sub.get_subject_median(data).to_dict(orient="records")


@router.get("/pass-count")
def pass_count():
    data = get_students()
    return sub.get_pass_count(data).to_dict(orient="records")


@router.get("/fail-count")
def fail_count():
    data = get_students()
    return sub.get_fail_count(data).to_dict(orient="records")


@router.get("/pass-percentage")
def pass_percentage():
    data = get_students()
    return sub.get_pass_percentage(data).to_dict(orient="records")


@router.get("/best")
def best_subject():
    data = get_students()
    return sub.get_best_subject(data).to_dict(orient="records")[0]


@router.get("/weak")
def weak_subject():
    data = get_students()
    return sub.get_weak_subject(data).to_dict(orient="records")[0]