# Phân tích và thiết kế giải pháp (Ngắn gọn)
# 1. Phân tích Input/Output
# Dữ liệu hệ thống: 3 danh sách song song liên kết qua chỉ số (index):

# branch_names (List[str])

# daily_revenues (List[int])

# target_achieved (List[bool])

# Input: Lựa chọn menu (String) và các lệnh điều hướng từ bàn phím.

# Output: Báo cáo doanh thu dạng bảng căn lề, thông tin chi nhánh Max/Min, danh sách failed_branches và thông báo lỗi tương ứng.

# 2. Phương pháp giải quyết nghiệp vụ & Edge Cases
# Chức năng 1 (In bảng): Dùng vòng lặp for i in range(len(branch_names)) để duyệt song song 3 danh sách. Sử dụng f-string định dạng căn lề (ví dụ: {chuoi:<25}) để tạo bảng ngay ngắn. Sử dụng hàm sum(daily_revenues) tính tổng doanh thu.

# Chức năng 2 (Max/Min): Dùng max(daily_revenues) và min(daily_revenues) để tìm giá trị biên. Sau đó dùng phương thức .index(gia_tri) trên danh sách doanh thu để tìm ra chỉ số vị trí, từ đó truy xuất ra tên chi nhánh tương ứng.

# Chức năng 3 (Lọc cơ sở kém): Duyệt danh sách bằng vòng lặp, kiểm tra điều kiện if target_achieved[i] == False. Nếu đúng, append() tên chi nhánh vào list failed_branches.

# Bẫy dữ liệu Menu (Nhập sai/Nhập chữ): Kiểm tra cấu trúc rẽ nhánh if-elif-else

branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")
    
    user_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    print("-" * 65)
    
    if user_choice == "1":
        print(f"{'STT':<5}{'Tên Chi Nhánh':<25}{'Doanh Thu (VNĐ)':<20}{'Trạng Thái':<10}")
        print("-" * 65)
        for i in range(len(branch_names)):
            status_str = "Đạt" if target_achieved[i] else "Không Đạt"
            print(f"{i+1:<5}{branch_names[i]:<25}{daily_revenues[i]:<20,}{status_str:<10}")
        print("-" * 65)
        print(f"Tổng doanh thu toàn hệ thống: {sum(daily_revenues):,} VNĐ")
        
    elif user_choice == "2":
        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)
        
        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)
        
        print(f"Chi nhánh có doanh thu CAO NHẤT: {branch_names[max_index]} ({max_revenue:,} VNĐ)")
        print(f"Chi nhánh có doanh thu THẤP NHẤT: {branch_names[min_index]} ({min_revenue:,} VNĐ)")
        
    elif user_choice == "3":
        failed_branches = []
        for i in range(len(target_achieved)):
            if not target_achieved[i]:
                failed_branches.append(branch_names[i])
        print("Danh sách cơ sở không đạt chỉ tiêu (failed_branches):")
        print(failed_branches)
        
    elif user_choice == "4":
        print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break
        
    else:
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")