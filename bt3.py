import itertools
teams = []
matching = []
def enter_new_teams(list):
    print("--- NHẬP DANH SÁCH ---")
    while True:
        clean_team = []
        ent_team = input("Nhập các đội (cách nhau bởi dấu phẩy): ").strip().upper().split(",")
        for i in ent_team:
            clean_team.append(i.strip())
        if len(clean_team) != len(set(clean_team)):
            print("Dữ liệu bị trùng lặp, vui lòng nhập lại!")
        else:
            for i in ent_team:
                list.append(i.strip())
            break
    print(f"Đã ghi nhận {len(list)} đội: {list}")

def math_sched(list):
    global matching
    numb = 0
    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    combination = itertools.combinations(list, 2)
    for i in combination:
        numb+=1
        print(f"{numb}. {i[0].strip()} vs {i[1].strip()}")
        matching.append(f"{i[0].strip()} vs {i[1].strip()}")
    print(f"Tổng số trận đấu: {numb}")

def match_id(list):
    ids = []
    numb = 0
    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    for i in list:
        numb+=1
        parts = i.split("vs")
        ids.append(f"M0{numb}-{parts[0].strip()[0:3]:X<3}-{parts[1].strip()[0:3]:X<3}")
    for i in ids:
        print(f"{i}")
    
        

while True:
    check_decision = input("""============= ESPORTS MATCHMAKER =============
1. Nhập danh sách Đội tuyển
2. Tạo lịch thi đấu (Combinations)
3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)
4. Đóng hệ thống
==============================================
Chọn chức năng (1-4): """).strip()
    if check_decision == "":
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")
    elif not check_decision.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")
    else:
        decision = int(check_decision)
        match decision:
            case 1:
                enter_new_teams(teams)
            case 2:
                if len(teams)<2:
                    print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
                else:
                    math_sched(teams)
            case 3:
                if len(matching) <=0:
                    print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
                else:
                    match_id(matching)
            case 4:
                print("Đóng hệ thống")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")



'''
Bẫy 1 — Số lượng đội không đủ: Tại chức năng 2, nếu teams_list có ít hơn 2 đội, hệ thống không thể bốc thăm. Phải in ra cảnh báo: "Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu."
    sử dụng if-else và len để kiểm tra độ dài của biến lưu dữ liệu số lượng đội
Bẫy 2 — Vi phạm trình tự: Tại chức năng 3, nếu người dùng chọn phát sinh mã ID khi match_schedule vẫn đang rỗng (chưa chạy chức năng 2), hệ thống phải chặn lại: "Vui lòng tạo lịch thi đấu trước khi sinh mã ID."
    cũng như bẫy 1, nhưng sẽ so sánh với biến lưu trữ lịch thi đấu 
Bẫy 3 — Tên đội trùng lặp: Tại chức năng 1, nếu người dùng nhập hai đội có tên giống hệt nhau (Ví dụ: T1, GEN.G, T1), cần có bước xử lý (dùng set hoặc cấu trúc kiểm tra) để lọc bỏ tên trùng trước khi đưa vào teams_list.
    sử dụn set ddeer loại bỏ nhưungx phần tử trùng lặp trong nhập liệu và so sánh len của chuỗi gốc với sau khi dùng set nnếu khác độ dài thì thông báo trùng lặp
'''