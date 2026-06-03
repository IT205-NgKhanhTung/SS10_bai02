import os

playlist = [
    "Chung Ta Cua Tuong Lai - Son Tung M-TP",
    "Noi Nay Co Anh - Son Tung M-TP",
    "Sau Loi Tu Khuoc - Phan Manh Quynh"
]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def view_playlist(is_sub_menu=False):
    if not playlist:
        print("\nDanh sách phát hiện đang trống.")
        return False
    
    print("\n--- DANH SÁCH PHÁT NHẠC ---")
    for idx, song in enumerate(playlist, start=1):
        print(f"[{idx}] {song}")
    print(f"Tổng số bài hát: {len(playlist)}")
    return True

def add_song():
    while True:
        print("\n--- CHỨC NĂNG 1: THÊM BÀI HÁT ---")
        print("[1] Thêm bài hát vào cuối danh sách")
        print("[2] Chèn bài hát vào vị trí bất kỳ")
        print("[3] Quay lại menu chính")
        
        choice = input("Mời bạn chọn cách thêm (1-3): ").strip()
        
        if choice == '1':
            song_name = input("Nhập tên bài hát - ca sĩ: ").strip()
            if not song_name:
                print("Lỗi: Tên bài hát không được để trống!")
                continue
            playlist.append(song_name)
            print(f"Đã thêm bài hát [{song_name}] vào cuối danh sách!")
            
        elif choice == '2':
            if not playlist:
                print("Danh sách trống, tự động chuyển về thêm vào cuối.")
                song_name = input("Nhập tên bài hát - ca sĩ: ").strip()
                if song_name:
                    playlist.append(song_name)
                    print(f"Đã thêm bài hát [{song_name}] vào cuối danh sách!")
                continue
                
            try:
                pos = int(input(f"Nhập vị trí muốn chèn (1 đến {len(playlist) + 1}): ").strip())
                if 1 <= pos <= len(playlist) + 1:
                    song_name = input("Nhập tên bài hát - ca sĩ: ").strip()
                    if not song_name:
                        print("Lỗi: Tên bài hát không được để trống!")
                        continue
                    playlist.insert(pos - 1, song_name)
                    print(f"Đã chèn thành công bài hát vào vị trí số {pos}!")
                else:
                    print(f"Vị trí không hợp lệ. Hệ thống báo lỗi: 'Vị trí không hợp lệ.'")
            except ValueError:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")
                
        elif choice == '3':
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 3.")

def delete_song():
    if not view_playlist():
        return
        
    while True:
        print("\n--- CHỨC NĂNG 3: XÓA BÀI HÁT ---")
        print("[1] Xóa bài hát theo số thứ tự")
        print("[2] Quay lại menu chính")
        
        choice = input("Mời bạn chọn (1-2): ").strip()
        
        if choice == '1':
            if not playlist:
                print("Danh sách phát hiện đang trống.")
                break
            try:
                pos = int(input(f"Nhập số thứ tự bài hát cần xóa (1 đến {len(playlist)}): ").strip())
                if 1 <= pos <= len(playlist):
                    removed_song = playlist.pop(pos - 1)
                    print(f"Hệ thống đã gỡ bài hát [{removed_song}] khỏi danh sách!")
                else:
                    print("Không tìm thấy bài hát trong danh sách phát.")
            except ValueError:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")
        elif choice == '2':
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")

def sort_and_clear_menu():
    while True:
        print("\n--- CHỨC NĂNG 4: SẮP XẾP & LÀM SẠCH ---")
        print("[1] Sắp xếp lại danh sách phát (A-Z)")
        print("[2] Xóa toàn bộ bài hát (Làm trống danh sách)")
        print("[3] Quay lại menu chính")
        
        choice = input("Mời bạn chọn (1-3): ").strip()
        
        if choice == '1':
            if not playlist:
                print("Danh sách phát hiện đang trống.")
                continue
            playlist.sort()
            print("Đã sắp xếp lại danh sách phát nhạc theo thứ tự A-Z!")
            view_playlist()
        elif choice == '2':
            if not playlist:
                print("Danh sách phát hiện đang trống.")
                continue
            confirm = input("Bạn có chắc chắn muốn xóa toàn bộ danh sách? (Y/N): ").strip().upper()
            if confirm == 'Y':
                playlist.clear()
                print("Đã xóa toàn bộ bài hát. Danh sách phát nhạc trống!")
            else:
                print("Đã hủy thao tác.")
        elif choice == '3':
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 3.")

def main():
    while True:
        print("\n=============================================")
        print("      MUSIC PLAYLIST MANAGEMENT SYSTEM       ")
        print("=============================================")
        print("1. Thêm bài hát vào danh sách phát")
        print("2. Xem danh sách phát nhạc")
        print("3. Xóa bài hát khỏi danh sách")
        print("4. Sắp xếp và Làm sạch danh sách nhạc")
        print("5. Thoát chương trình")
        print("=============================================")
        
        choice = input("Mời bạn chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            add_song()
        elif choice == '2':
            view_playlist()
        elif choice == '3':
            delete_song()
        elif choice == '4':
            sort_and_clear_menu()
        elif choice == '5':
            print("\nCảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số!")
            
        input("\nNhấn Enter để quay lại Menu chính...")
        clear_screen()

if __name__ == "__main__":
    main()
