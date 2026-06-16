from datetime import (
    datetime,
    timedelta
)

def calculate_eta(
    flight_id,
    flight_list
):
    print(
        "\n----- TÍNH TOÁN THỜI GIAN "
        "HẠ CÁNH (ETA) -----"
    )

    target_id = input(
        "Nhập mã chuyến bay cần tính: "
    ).strip().upper()

    for flight in flight_list:

        if flight["flight_id"] == target_id:

            depart_time = datetime.strptime(
                flight["depart_time"],
                "%Y-%m-%d %H:%M:%S"
            )

            eta = (
                depart_time
                + timedelta(
                    minutes=flight["duration_min"]
                )
            )

            print(
                f"-> Chuyến bay "
                f"{target_id} "
                f"cất cánh lúc: "
                f"{flight['depart_time']}"
            )

            print(
                f"-> Thời gian hạ cánh "
                f"dự kiến (ETA): {eta}"
            )

            return

    print("Không tìm thấy chuyến bay.")