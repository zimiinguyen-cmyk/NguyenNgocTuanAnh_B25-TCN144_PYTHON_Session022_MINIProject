import logging

def show_devices(devices):
    if not devices:
        print("--- Hệ thống hiện chưa có thiết bị giám sát nào! ---")
        return
    
    print(f"{'MÃ TB':<10} | {'VỊ TRÍ PHÂN XƯỞNG':<25} | {'CHỈ SỐ CŨ':<12} | {'CHỈ SỐ MỚI':<12} | {'TRẠNG THÁI'}")
    print("-" * 85)
    for d in devices:
        print(f"{d['id']:<10} | {d['location']:<25} | {d['old_index']:<12} | {d['new_index']:<12} | {d['status']}")

def update_indices(devices):
    m_id = input("Nhập mã thiết bị: ").strip()
    device = next((d for d in devices if d['id'] == m_id), None)
    
    if not device:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong hệ thống!")
        return

    try:
        old_idx = float(input("Nhập chỉ số cũ: "))
        new_idx = float(input("Nhập chỉ số mới: "))
        
        if old_idx < 0 or new_idx < 0 or new_idx < old_idx:
            print("[Lỗi] (ERR-E02): Chỉ số phải >= 0 và Chỉ số mới >= Chỉ số cũ!")
        else:
            device['old_index'] = old_idx
            device['new_index'] = new_idx
            print(f"[Thành công]: Thiết bị {m_id} đã được cập nhật số liệu mới.")
    except ValueError:
        print("[Lỗi]: Dữ liệu nhập vào phải là số!")

def activate_overload_warning(devices):
    m_id = input("Nhập mã thiết bị cần duyệt: ").strip()
    device = next((d for d in devices if d['id'] == m_id), None)
    
    if not device:
        print("[Lỗi] (ERR-E01): Mã thiết bị không tồn tại!")
        return
    
    if device['status'] == 'Overload':
        print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        return
        
    consumption = device['new_index'] - device['old_index']
    if consumption > 5000:
        device['status'] = 'Overload'
        print(f"Tìm thấy thiết bị tại: {device['location']} (Lượng tiêu thụ: {consumption} kWh)")
        logging.warning(f"[Cảnh báo]: Thiết bị {m_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!")
        print(f"[Thành công]: Thiết bị {m_id} đã được kích hoạt trạng thái OVERLOAD!")
    else:
        print(f"Thiết bị {m_id} đang vận hành bình thường (Tiêu thụ: {consumption} kWh).")

def calculate_energy_financials(devices):
    total_consumption = sum(d['new_index'] - d['old_index'] for d in devices)
    discount_rate = 0.03 if total_consumption >= 50000 else 0.0
    total_cost = total_consumption * 3000 * (1 - discount_rate)
    return (total_consumption, discount_rate, total_cost)

def show_financial_report(devices):
    total, rate, cost = calculate_energy_financials(devices)
    print("--- BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ---")
    print(f"+ Tổng lượng điện tiêu thụ thực tế: {total:,} kWh")
    print(f"+ Tỷ lệ chiết khấu áp dụng: {int(rate*100)}%")
    print(f"+ Tổng chi phí năng lượng sau chiết khấu: {cost:,.0f} VND")

def main():
    logging.basicConfig(
        level=logging.WARNING,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    
    devices_main = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]
    
    while True:
        print('''
        ==== SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN =====
        1. Xem danh sách thiết bị giám sát
        2. Cập nhật chỉ số điện tiêu thụ (Check-in)
        3. Kích hoạt trạng thái cảnh báo quá tải
        4. Tính tổng lượng điện & Chi phí năng lượng
        5. Thoát chương trình
        ===============================================
        ''')
        
        try:
            choice = int(input("Mời chọn chức năng (1-5): "))
        except ValueError:
            print("[Lỗi]: Vui lòng nhập số từ 1 đến 5!")
            continue
            
        match choice:
            case 1:
                show_devices(devices_main)
            case 2:
                update_indices(devices_main)
            case 3:
                activate_overload_warning(devices_main)
            case 4:
                show_financial_report(devices_main)
            case 5:
                print("Cảm ơn bạn đã sử dụng Smart Energy Monitor!")
                print("[Chương trình kết thúc]")
                break
            case _:
                print("[Lỗi]: Vui lòng chọn từ 1 đến 5!")

if __name__ == "__main__":
    main()