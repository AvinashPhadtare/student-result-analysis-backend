import pandas as pd
import numpy as np

from app.database.connection import get_students
from app.services.subject_service import PASSING_MARK


'''
-------------------------------------------------------------------------
-------------------------------------------------------------------------

Main purpose: "How did each student perform?"

-------------------------------------------------------------------------
-------------------------------------------------------------------------'''


# -----------------------------------------------------------------------
# Helper function
# -----------------------------------------------------------------------
# This function adds Total and Percentage to a copy of the student data.
# Using copy() prevents us from accidentally changing the original data.
# -----------------------------------------------------------------------

def _prepare_student_data(data):
    data = data.copy()

    # Calculate total marks of each student
    data["Total"] = data[["DSP", "DMS", "DTE", "SML", "DST"]].sum(axis=1)

    # Calculate percentage
    # There are 5 subjects and each subject is out of 100.
    data["percentage"] = data["Total"] / 5

    return data


# -----------------------------------------------------------------------
# Get total marks of each student
# -----------------------------------------------------------------------

def get_total_marks(data):
    data = data.copy()

    data["Total"] = data[["DSP", "DMS", "DTE", "SML", "DST"]].sum(axis=1)

    return data[["roll_no", "name", "Total"]]


# -----------------------------------------------------------------------
# Get percentage of each student
# -----------------------------------------------------------------------

def get_percentage(data):
    data = _prepare_student_data(data)

       return data[["roll_no", "name", "DSP", "DMS", "DTE", "SML", "DST", "Total", "percentage"]]

# -----------------------------------------------------------------------
# Assign grade based on percentage
# -----------------------------------------------------------------------

def get_grade(data):
    data = _prepare_student_data(data)

    conditions = [
        data["percentage"] >= 90,
        (data["percentage"] >= 75) & (data["percentage"] < 90),
        (data["percentage"] >= 60) & (data["percentage"] < 75),
        (data["percentage"] >= PASSING_MARK) & (data["percentage"] < 60),
        data["percentage"] < PASSING_MARK
    ]

    grades = ["A+", "A", "B", "C", "F"]

    data["Grade"] = np.select(
        conditions,
        grades,
        default="Unknown"
    )

    return data[["roll_no", "name", "percentage", "Grade"]]


# -----------------------------------------------------------------------
# Determine PASS or FAIL
# -----------------------------------------------------------------------

def get_result_status(data):
    data = _prepare_student_data(data)

    conditions = [
        data["percentage"] >= PASSING_MARK,
        data["percentage"] < PASSING_MARK
    ]

    results = ["PASS", "FAIL"]

    data["result"] = np.select(
        conditions,
        results,
        default="FAIL"
    )

    return data[["roll_no", "name", "percentage", "result"]]


# -----------------------------------------------------------------------
# Find student with highest percentage
# -----------------------------------------------------------------------

def get_topper(data):
    data = _prepare_student_data(data)

    topper = data.loc[[data["percentage"].idxmax()]]

    return topper[["roll_no", "name", "percentage"]]


# -----------------------------------------------------------------------
# Find top 5 students
# -----------------------------------------------------------------------

def get_top_5(data):
    data = _prepare_student_data(data)

    top_5 = data.sort_values(
        "percentage",
        ascending=False
    ).head(5)

    return top_5[["roll_no", "name", "percentage"]]


# -----------------------------------------------------------------------
# Find last 5 students
# -----------------------------------------------------------------------

def get_last_5(data):
    data = _prepare_student_data(data)

    last_5 = data.sort_values(
        "percentage",
        ascending=True
    ).head(5)

    return last_5[["roll_no", "name", "percentage"]]


# -----------------------------------------------------------------------
# Assign rank to each student
# -----------------------------------------------------------------------

def get_rank(data):
    data = _prepare_student_data(data)

    data["rank"] = data["percentage"].rank(
        ascending=False,
        method="min"
    )

    return data[["roll_no", "name", "percentage", "rank"]]


# -----------------------------------------------------------------------
# Get details of a particular student
# -----------------------------------------------------------------------

def get_student_details(data, roll_no):

    data = _prepare_student_data(data)

    # Find the requested student
    student = data[data["roll_no"] == roll_no].copy()

    # If roll number does not exist, return empty DataFrame
    if student.empty:
        return student

    # Calculate rank
    data["rank"] = data["percentage"].rank(
        ascending=False,
        method="min"
    )

    # Calculate grade
    conditions = [
        data["percentage"] >= 90,
        (data["percentage"] >= 75) & (data["percentage"] < 90),
        (data["percentage"] >= 60) & (data["percentage"] < 75),
        (data["percentage"] >= 40) & (data["percentage"] < 60),
        data["percentage"] < 40
    ]

    grades = ["A+", "A", "B", "C", "F"]

    data["Grade"] = np.select(
        conditions,
        grades,
        default="Unknown"
    )

    # Get rank and grade for requested student
    student = data[data["roll_no"] == roll_no].copy()

    return student[
        [
            "roll_no",
            "name",
            "DSP",
            "DMS",
            "DTE",
            "SML",
            "DST",
            "Total",
            "percentage",
            "Grade",
            "rank"
        ]
    ]
