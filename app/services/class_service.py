import pandas as pd

from app.services import student_service as stud
from app.services import subject_service as sub


'''
-----------------------------------------------------------------------------------------
-----------------------------------------------------------------------------------------

Main purpose: "How did the entire class perform?"

-----------------------------------------------------------------------------------------
-----------------------------------------------------------------------------------------
'''


# -----------------------------------------------------------------------
# Overall class average
# -----------------------------------------------------------------------

def get_class_average(data):
    percentage = stud.get_percentage(data)

    class_average = percentage["percentage"].mean()

    return class_average


# -----------------------------------------------------------------------
# Student with highest overall percentage
# -----------------------------------------------------------------------

def get_class_highest(data):
    percentage = stud.get_percentage(data)

    # Get row containing highest percentage
    highest_index = percentage["percentage"].idxmax()

    # Get the actual roll number from the DataFrame
    roll_no = percentage.loc[highest_index, "roll_no"]

    # Get complete details of that student
    highest_student = stud.get_student_details(
        data,
        roll_no
    )

    return highest_student[
        ["roll_no", "name", "percentage", "Grade", "rank"]
    ]


# -----------------------------------------------------------------------
# Student with lowest overall percentage
# -----------------------------------------------------------------------

def get_class_lowest(data):
    percentage = stud.get_percentage(data)

    # Get row containing lowest percentage
    lowest_index = percentage["percentage"].idxmin()

    # Get the actual roll number
    roll_no = percentage.loc[lowest_index, "roll_no"]

    # Get complete details of that student
    lowest_student = stud.get_student_details(
        data,
        roll_no
    )

    return lowest_student[
        ["roll_no", "name", "percentage", "Grade", "rank"]
    ]


# -----------------------------------------------------------------------
# Count how many students passed and failed
# -----------------------------------------------------------------------

def get_pass_fail_count(data):
    result = stud.get_result_status(data)

    pass_fail_count = result["result"].value_counts()

    # Make sure both PASS and FAIL columns exist
    passed = int(pass_fail_count.get("PASS", 0))
    failed = int(pass_fail_count.get("FAIL", 0))

    return pd.DataFrame({
        "PASS": [passed],
        "FAIL": [failed]
    })


# -----------------------------------------------------------------------
# Overall class pass and fail percentage
# -----------------------------------------------------------------------

def get_class_pass_fail_percentage(data):
    pass_fail_count = get_pass_fail_count(data)

    total_students = (
        pass_fail_count["PASS"].iloc[0]
        + pass_fail_count["FAIL"].iloc[0]
    )

    # Prevent division by zero
    if total_students == 0:
        return pd.DataFrame({
            "pass_percentage": [0.0],
            "fail_percentage": [0.0]
        })

    pass_percentage = (
        pass_fail_count["PASS"].iloc[0]
        / total_students
    ) * 100

    fail_percentage = (
        pass_fail_count["FAIL"].iloc[0]
        / total_students
    ) * 100

    return pd.DataFrame({
        "pass_percentage": [pass_percentage],
        "fail_percentage": [fail_percentage]
    })


# -----------------------------------------------------------------------
# Count how many students received each grade
# -----------------------------------------------------------------------

def get_grade_distribution(data):
    grades = stud.get_grade(data)

    grade_distribution = (
        grades["Grade"]
        .value_counts()
        .sort_index()
    )

    return grade_distribution.rename_axis(
        "Grade"
    ).reset_index(
        name="Count"
    )


# -----------------------------------------------------------------------
# Median percentage of the class
# -----------------------------------------------------------------------

def get_class_median(data):
    percentage = stud.get_percentage(data)

    return percentage["percentage"].median()


# -----------------------------------------------------------------------
# Overall class statistical summary
# -----------------------------------------------------------------------

def get_class_statistics(data):

    pass_fail_count = get_pass_fail_count(data)

    pass_fail_percentage = get_class_pass_fail_percentage(data)

    summary = {
        "Total_Students": len(data),

        "Class_Average": float(
            get_class_average(data)
        ),

        "Highest_Percentage": float(
            get_class_highest(data)["percentage"].iloc[0]
        ),

        "Lowest_Percentage": float(
            get_class_lowest(data)["percentage"].iloc[0]
        ),

        "Passed_Students": int(
            pass_fail_count["PASS"].iloc[0]
        ),

        "Failed_Students": int(
            pass_fail_count["FAIL"].iloc[0]
        ),

        "Pass_Percentage": float(
            pass_fail_percentage["pass_percentage"].iloc[0]
        ),

        "Fail_Percentage": float(
            pass_fail_percentage["fail_percentage"].iloc[0]
        )
    }

    return pd.Series(summary)