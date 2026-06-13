from datetime import datetime, timedelta

def validate_datetime_format(time_str):
    """
    Kiểm tra chuỗi nhập vào có đúng định dạng YYYY-MM-DD HH:MM:SS và hợp lệ hay không
    """
    try:
        datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S")
        return True
    except ValueError:
        return False

def predict_eta(departure_str, distance_km, speed=60):
    """
    Tính thời gian đến nơi dự kiến (ETA) dựa trên thời gian khởi hành và quãng đường
    """
    time_format = "%Y-%m-%d %H:%M:%S"
    departure_time = datetime.strptime(departure_str, time_format)
    hours_needed = distance_km / speed
    return departure_time + timedelta(hours=hours_needed)