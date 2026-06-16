# PHẦN 1: PHÂN TÍCH THIẾT KẾ
# Cấu trúc thư mục
# rikkei_learning_tools/
# │
# ├── main.py
# │
# ├── data/
# │   └── students.py
# │
# ├── utils/
# │   ├── __init__.py
# │   ├── score_utils.py
# │   ├── string_utils.py
# │   └── random_utils.py
# │
# └── reports/
#     ├── __init__.py
#     └── report_generator.py
# Module: score_utils.py

# Vai trò: Xử lý điểm số.

# Các hàm:

# calculate_average(scores)
# classify_student(average)

# Kiểu import:

# from utils.score_utils import calculate_average
# Hàm calculate_average(scores)

# Input:

# [8.5, 7.0, 9.0]

# Output:

# 8.17

# Pseudocode

# Nếu danh sách rỗng:
#     trả về 0

# Duyệt từng phần tử
# Nếu là số:
#     cộng vào tổng

# Nếu không có điểm hợp lệ:
#     trả về 0

# Trả về tổng / số lượng điểm hợp lệ
# Hàm classify_student(average)

# Input

# 8.17

# Output

# "Giỏi"
# Module: string_utils.py
# Hàm normalize_student_names(records)

# Input

# [
#  {
#   "name":"  nguyễn   văn   an "
#  }
# ]

# Output

# Nguyễn Văn An

# Pseudocode

# strip()
# split()
# join()
# title()
# Module: random_utils.py
# Hàm generate_assignment_code()

# Input

# Không có

# Output

# PY-A8K2

# Pseudocode

# Tạo chuỗi gồm:
# A-Z + 0-9

# Random 4 ký tự

# Ghép PY-
# Module: report_generator.py
# Hàm display_student_scores(records)

# Input

# student_records

# Output

# Danh sách sinh viên
# Hàm export_learning_report(records)

# Input

# student_records

# Output

# learning_report.txt

# Pseudocode

# Tính:
# Tổng SV
# SV đạt
# SV chưa đạt

# Ghi file txt

# Lấy thời gian hiện tại bằng datetime

# Thông báo bằng colorama
# Hàm main()

# Vai trò

# Điều hướng menu.

# Luồng xử lý

# while True

# Hiển thị menu

# Nhận lựa chọn

# Gọi hàm tương ứng

# 5 -> thoát


import data.students as student_data

from reports.report_generator import (
    display_student_scores,
    export_learning_report
)

from utils.string_utils import (
    normalize_student_names
)

from utils.random_utils import (
    generate_assignment_code
)


def main():

    while True:

        print(
            "\n===== HỆ THỐNG TIỆN ÍCH HỌC TẬP "
            "RIKKEI ACADEMY ====="
        )

        print("1. Xem danh sách sinh viên")
        print("2. Chuẩn hóa tên sinh viên")
        print("3. Sinh mã bài tập ngẫu nhiên")
        print("4. Xuất báo cáo học tập")
        print("5. Thoát")

        try:

            choice = int(
                input(
                    "Chọn chức năng (1-5): "
                )
            )

            match choice:

                case 1:
                    display_student_scores(
                        student_data.student_records
                    )

                case 2:
                    normalize_student_names(
                        student_data.student_records
                    )

                case 3:
                    generate_assignment_code()

                case 4:
                    export_learning_report(
                        student_data.student_records
                    )

                case 5:
                    print(
                        "Cảm ơn bạn đã sử dụng hệ thống!"
                    )
                    break

                case _:
                    print(
                        "Chức năng không hợp lệ. "
                        "Vui lòng chọn từ 1 đến 5."
                    )

        except ValueError:

            print(
                "Chức năng không hợp lệ. "
                "Vui lòng chọn từ 1 đến 5."
            )


if __name__ == "__main__":
    main()