from datetime import datetime
from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta, validate_datetime_format

def display_all_shipments(shipments):
    print("\n====== KẾT QUẢ ĐIỀU PHỐI TRA CỨU =======")
    time_format = "%Y-%m-%d %H:%M:%S"
    for shipment in shipments:
        shipment_id = shipment["id"]
        distance = calculate_distance(
            shipment["from_lat"], shipment["from_lon"], 
            shipment["to_lat"], shipment["to_lon"]
        )
        eta = predict_eta(shipment["depart"], distance)
        deadline_time = datetime.strptime(shipment["deadline"], time_format)
        
        if eta > deadline_time:
            status = f"CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {shipment['deadline'].split()[1]})"
        else:
            status = "AN TOÀN (Kịp tiến độ trước deadline)"
            
        print(f"[CHUYẾN XE {shipment_id}]")
        print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
        print(f" + Thời gian khởi hành: {shipment['depart']}")
        print(f" + Dự kiến cập bến (ETA): {eta.strftime(time_format)}")
        print(f" + Trạng thái: {status}")
        print()
    print("========================================================")

def main():
    shipments = [
        {"id": "TRK-001", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 10.8231, "to_lon": 106.6297, "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"},
        {"id": "TRK-002", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 16.0544, "to_lon": 108.2022, "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"},
    ]
    
    create_log_dir("logs")
    print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")
    print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")
    
    while True:
        choice = input("""
--- MENU ĐIỀU PHỐI VẬN TẢI ---")
1. Xem danh sách và đánh giá hành trình
2. Thêm chuyến xe mới (Có bộ lọc kiểm tra dữ liệu)
3. Thoát chương trình"       
Chọn chức năng (1-3): """).strip()
        match choice:
            case '1':
                display_all_shipments(shipments)  
            case '2':
                print("\n--- THÊM CHUYẾN XE MỚI ---")
                shipment_id = input("Nhập mã chuyến xe: ").strip()
                if not shipment_id:
                    print("Thất bại: Mã chuyến xe không được để trống!")
                    continue
                    
                is_duplicate = False
                for s in shipments:
                    if s["id"] == shipment_id:
                        is_duplicate = True
                        break
                if is_duplicate:
                    print(f"Thất bại: Mã chuyến xe {shipment_id} đã tồn tại trên hệ thống!")
                    continue
                
                try:
                    from_lat = float(input("Nhập vĩ độ kho đi (From Lat): "))
                    from_lon = float(input("Nhập kinh độ kho đi (From Lon): "))
                    to_lat = float(input("Nhập vĩ độ kho đến (To Lat): "))
                    to_lon = float(input("Nhập kinh độ kho đến (To Lon): "))
                except ValueError:
                    print("Thất bại: Tọa độ bắt buộc phải là một dãy số thập phân!")
                    continue
                    
                depart = input("Nhập thời gian khởi hành (YYYY-MM-DD HH:MM:SS): ").strip()
                if not validate_datetime_format(depart):
                    print("Thất bại: Thời gian khởi hành không đúng định dạng hoặc không hợp lệ!")
                    continue
                    
                deadline = input("Nhập thời gian deadline (YYYY-MM-DD HH:MM:SS): ").strip()
                if not validate_datetime_format(deadline):
                    print("Thất bại: Thời gian deadline không đúng định dạng hoặc không hợp lệ!")
                    continue
                    
                time_format = "%Y-%m-%d %H:%M:%S"
                t_depart = datetime.strptime(depart, time_format)
                t_deadline = datetime.strptime(deadline, time_format)
                if t_deadline <= t_depart:
                    print("Thất bại: Thời gian hạn chót (Deadline) không thể trước hoặc bằng thời gian khởi hành!")
                    continue
                
                new_shipment = {
                    "id": shipment_id,
                    "from_lat": from_lat, "from_lon": from_lon,
                    "to_lat": to_lat, "to_lon": to_lon,
                    "depart": depart, "deadline": deadline
                }
                shipments.append(new_shipment)
                print(f"Thành công: Đã bổ sung chuyến xe {shipment_id} vào danh sách điều phối!")
                
            case "3":
                print("Đã thoát chương trình.")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 3.")

if __name__ == "__main__":
    main()