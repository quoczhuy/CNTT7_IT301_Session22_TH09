"""Chương trình menu dòng lệnh báo cáo sản lượng Vinamilk. Chạy: python main.py"""
from san_luong import make_output, parse_requests, fast_report, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINAMILK - BÁO CÁO SẢN LƯỢNG THEO NGÀY =====")
    print("1. Xem sản lượng từng ngày")
    print("2. Chạy loạt yêu cầu")
    print("3. Đo bản cũ và bản mới")
    print("4. Thoát")


def show_result(request, result):
    """Có sẵn. In kết quả của một yêu cầu."""
    if request[0] == "T":
        print("Ngày %d đến %d: %d nghìn hộp" % (request[1], request[2], result))
    else:
        print("Kỳ %d ngày cao nhất: ngày %d đến %d, %d nghìn hộp" % (request[1], result[0], result[0] + request[1] - 1, result[1]))


def main():
    """Vòng lặp menu dùng fast_report; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    output = make_output()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            if choice == "1":
                for day, val in enumerate(output, 1):
                    print(f"Ngày {day}: {val} nghìn hộp")
                print(f"Có {len(output)} ngày")
            elif choice == "2":
                text = input("Các yêu cầu (T a b hoặc K k, cách nhau bởi ;): ")
                reqs = parse_requests(text, len(output))
                results = fast_report(output, reqs)
                for req, res in zip(reqs, results):
                    show_result(req, res)
                print(f"Đã chạy {len(reqs)} yêu cầu")
            elif choice == "3":
                print("n | bản cũ (ms) | bản mới (ms)")
                for n, t_old, t_new in benchmark():
                    print(f"n={n} | {t_old:.1f} | {t_new:.2f}")
            elif choice == "4":
                print("Đã lưu báo cáo sản lượng. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()
