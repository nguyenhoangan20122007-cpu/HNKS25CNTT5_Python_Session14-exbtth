grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print('--- BẢNG ĐIỂM HỌC SINH ---')
    print(f'{'Mã SV' :<8} | {'Tên học sinh' :<20} | {'Điểm Toán' :<10} | {'Điểm Anh' :<10} | {'Điểm trung bình' :<10}')
    for i in book:
        print(f'{i['id'] :<8} | {i['name'] :<20} | {i['info'][0] :<10} | {i['info'][1] :<10} | {(i['info'][0] + i['info'][1]) / 2}')

def add_student(book):
    while True :
        new_id = input('Nhập mã SV : ').strip().upper()
        flag = 1
        for i in book:
            if new_id == i['id']:
                print(f'Lỗi: Mã học sinh {new_id} đã tồn tại! Vui lòng nhập mã khác.')
                flag = 0
                break
        if flag == 1:
            new_name = input('Nhập tên SV : ').strip().title()
            new_math_score = float(input('Nhập điểm toán : '))
            new_english_score = float(input('Nhập điểm tiếng anh : '))

            book.append({
                'id' : new_id,
                'name' : new_name,
                'info' : (new_math_score , new_english_score)
            })

            print(f'Thành công : Đã thêm SV {new_id} vào hệ thống !')
            break

def update_scores(book):
    while True:
        update_id = input('Nhập mã SV cần cập nhật : ').strip().upper()

        flag = None

        for i in book:
            if update_id == i['id']:
                flag = i
                break
        if flag is None :
            print(f'Không có SV có mã {update_id} ! Vui lòng nhập lại !')
            continue
        else :
            update_math = float(input('Nhập điểm toán mới : '))
            update_english = float(input('Nhập điểm tiếng anh mới : '))

            flag['info'] = (update_math , update_english)

            print(f'Đã cập nhật điểm cho sinh viên {update_id} thành công !')
            break

def delete_student(book):
    while True :
        delete_id = input('Nhập mã SV cần xóa : ').strip().upper()

        flag = 1

        for i in book:
            if delete_id == i['id']:
                flag = 0 
                book.remove(i)
                print(f'Thành công : Đã xóa hồ sơ sinh viên {delete_id} thành công !')
                break
        if flag == 1:
            print(f'Không có SV có mã {delete_id} ! Vui lòng nhập lại !')
            break
if __name__ == '__main__':
    while True :
        choice = input('''
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5): ''')
        
        if not choice.isdigit():
            print('Lựa chọn không hợp lệ ! Nhập từ 1 - 5 !')
            continue

        choice = int(choice)

        if choice == 1:
            display_grades(grade_book)
        elif choice == 2:
            add_student(grade_book)
        elif choice == 3:
            update_scores(grade_book)
        elif choice == 4:
            delete_student(grade_book)
        elif choice == 5:
            print('Thoát chương trình !')
            break
        else :
            print('Lựa chọn không hợp lệ ! Nhập lựa chọn từ 1 - 5 !')