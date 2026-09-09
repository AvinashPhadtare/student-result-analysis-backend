import pandas as pd


'''
-------------------------------------------------------------------------
-------------------------------------------------------------------------

Main purpose: "How did the class perform in each subject?"

-------------------------------------------------------------------------
-------------------------------------------------------------------------
'''


# List of all subjects
SUBJECTS = ["DSP", "DMS", "DTE", "SML", "DST"]
# single source of truth for pass/fail everywhere
PASSING_MARK = 40


# Average marks of each subject

def get_subject_avg(data):
    data = data.copy()
    average = data[SUBJECTS].mean()
    return average


# Highest mark in each subject

def get_subject_topper(data):
    data = data.copy()
    topper = []

    for subject in SUBJECTS:
        # Get index of student having highest marks
        index = data[subject].idxmax()

        # Get student name
        topper_name = data.loc[index, "name"]

        # Get marks
        subject_marks = data.loc[index, subject]

        topper.append([
            subject,
            topper_name,
            subject_marks
        ])

    return pd.DataFrame(
        topper,
        columns=["Subject", "Name", "Marks"]
    )


# Lowest mark in each subject

def get_sub_lowest(data):
    data = data.copy()

    lowest = []

    for subject in SUBJECTS:

        # Get index of student having lowest marks
        index = data[subject].idxmin()

        # Get student name
        lowest_name = data.loc[index, "name"]

        # Get marks
        subject_marks = data.loc[index, subject]

        lowest.append([
            subject,
            lowest_name,
            subject_marks
        ])

    return pd.DataFrame(
        lowest,
        columns=["Subject", "Name", "Marks"]
    )


# Median marks of each subject

def get_subject_median(data):
    data = data.copy()

    median_values = data[SUBJECTS].median()

    return pd.DataFrame({
        "Subject": median_values.index,
        "Median": median_values.values
    })


# Number of students passing each subject

def get_pass_count(data):
    data = data.copy()

    # Currently using 40 as the passing mark.
    pass_status = data[SUBJECTS] >= PASSING_MARK 

    pass_count = {}

    for subject in SUBJECTS:
        pass_count[subject] = pass_status[subject].sum()

    return pd.DataFrame(
        list(pass_count.items()),
        columns=["Subject", "Pass_Count"]
    )


# -----------------------------------------------------------------------
# Number of students failing each subject
# -----------------------------------------------------------------------

def get_fail_count(data):
    data = data.copy()

    # Students with marks 40 or below are currently counted as failures.
    fail_status = data[SUBJECTS] < PASSING_MARK

    fail_count = {}

    for subject in SUBJECTS:
        fail_count[subject] = fail_status[subject].sum()

    return pd.DataFrame(
        list(fail_count.items()),
        columns=["Subject", "Fail_Count"]
    )


# -----------------------------------------------------------------------
# Pass percentage of each subject
# -----------------------------------------------------------------------

def get_pass_percentage(data):
    data = data.copy()

    pass_count_df = get_pass_count(data)

    total_students = len(data)

    return pd.DataFrame({
        "Subject": pass_count_df["Subject"],
        "Pass_Percentage":
            (pass_count_df["Pass_Count"] / total_students) * 100
    })


# -----------------------------------------------------------------------
# Subject with highest pass percentage
# -----------------------------------------------------------------------

def get_best_subject(data):
    data = data.copy()

    pass_percentage = get_pass_percentage(data)

    best_index = pass_percentage["Pass_Percentage"].idxmax()

    return pass_percentage.loc[[best_index]]


# -----------------------------------------------------------------------
# Subject with lowest pass percentage
# -----------------------------------------------------------------------

def get_weak_subject(data):
    data = data.copy()

    pass_percentage = get_pass_percentage(data)

    weak_index = pass_percentage["Pass_Percentage"].idxmin()

    return pass_percentage.loc[[weak_index]]