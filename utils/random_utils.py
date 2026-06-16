import random
import string


def generate_assignment_code():

    chars = (
        string.ascii_uppercase
        + string.digits
    )

    code = "".join(
        random.choices(chars, k=4)
    )

    print(
        "\n--- SINH MÃ BÀI TẬP ---"
    )

    print(
        f"Mã bài tập của bạn là: PY-{code}"
    )