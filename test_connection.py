# from app.database.connection import get_students


# data = get_students()

# print(data.head())
# print("\nTotal rows:", len(data))
# print("\nColumns:", list(data.columns))


# # test_student_service:-
# from app.database.connection import get_students
# from app.services.student_service import (
#     get_total_marks,
#     get_percentage,
#     get_grade,
#     get_result_status,
#     get_topper,
#     get_top_5,
#     get_last_5,
#     get_rank,
#     get_student_details
# )


# # # Get student data from MySQL
# data = get_students()

# print("\n========== TOTAL MARKS ==========")
# print(get_total_marks(data))

# print("\n========== PERCENTAGE ==========")
# print(get_percentage(data))

# print("\n========== GRADE ==========")
# print(get_grade(data))

# print("\n========== RESULT STATUS ==========")
# print(get_result_status(data))

# print("\n========== TOPPER ==========")
# print(get_topper(data))

# print("\n========== TOP 5 ==========")
# print(get_top_5(data))

# print("\n========== LAST 5 ==========")
# print(get_last_5(data))

# print("\n========== RANK ==========")
# print(get_rank(data))

# print("\n========== STUDENT DETAILS ==========")
# print(get_student_details(data, 101))



# # test_subject_service:-
# from app.database.connection import get_students

# from app.services.subject_service import (
#     get_subject_avg,
#     get_subject_topper,
#     get_sub_lowest,
#     get_subject_median,
#     get_pass_count,
#     get_fail_count,
#     get_pass_percentage,
#     get_best_subject,
#     get_weak_subject
# )


# # # Get data from MySQL
# data = get_students()


# print("\n========== SUBJECT AVERAGE ==========")
# print(get_subject_avg(data))


# print("\n========== SUBJECT TOPPERS ==========")
# print(get_subject_topper(data))


# print("\n========== SUBJECT LOWEST ==========")
# print(get_sub_lowest(data))


# print("\n========== SUBJECT MEDIAN ==========")
# print(get_subject_median(data))


# print("\n========== SUBJECT PASS COUNT ==========")
# print(get_pass_count(data))


# print("\n========== SUBJECT FAIL COUNT ==========")
# print(get_fail_count(data))


# print("\n========== SUBJECT PASS PERCENTAGE ==========")
# print(get_pass_percentage(data))


# print("\n========== BEST SUBJECT ==========")
# print(get_best_subject(data))


# print("\n========== WEAK SUBJECT ==========")
# print(get_weak_subject(data))




# # test_class_service:-
# from app.database.connection import get_students

# from app.services.class_service import (
#     get_class_average,
#     get_class_highest,
#     get_class_lowest,
#     get_pass_fail_count,
#     get_class_pass_fail_percentage,
#     get_grade_distribution,
#     get_class_median,
#     get_class_statistics
# )


# # Get student data from MySQL
# data = get_students()


# print("\n========== CLASS AVERAGE ==========")
# print(get_class_average(data))


# print("\n========== CLASS HIGHEST ==========")
# print(get_class_highest(data))


# print("\n========== CLASS LOWEST ==========")
# print(get_class_lowest(data))


# print("\n========== PASS / FAIL COUNT ==========")
# print(get_pass_fail_count(data))


# print("\n========== PASS / FAIL PERCENTAGE ==========")
# print(get_class_pass_fail_percentage(data))


# print("\n========== GRADE DISTRIBUTION ==========")
# print(get_grade_distribution(data))


# print("\n========== CLASS MEDIAN ==========")
# print(get_class_median(data))


# print("\n========== CLASS STATISTICS ==========")
# print(get_class_statistics(data))