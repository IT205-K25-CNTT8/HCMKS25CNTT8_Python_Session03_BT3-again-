#Input
#Người dùng nhập 3 lần, mỗi lần gồm:
#ma_nhan_vien → string
#ten_nhan_vien → string
#phong_ban → string

#Output
#Nếu hợp lệ → in Phiếu hồ sơ nhân sự
#Nếu không hợp lệ → in cảnh báo lỗi, KHÔNG in phiếu

#Dữ liệu KHÔNG được:Rỗng, Chỉ chứa khoảng trắng

#Thiết kế
#Lặp i từ 1 đến 3:
#    Nhập mã nhân viên
#    Nhập tên nhân viên
#    Nhập phòng ban

#    Nếu mã rỗng hoặc tên rỗng:
#        In lỗi
#    Ngược lại:
#        In phiếu hồ sơ

#Sau khi xong 3 lần:
#    In "Hoàn thành"


for i in range(1, 4):
    print("Nhập nhân viên", i)
    
    ma = input("Mã: ")
    ten = input("Tên: ")
    phong = input("Phòng ban: ")
    
    if ma == "" or ten == "":
        print("Lỗi rồi, nhập lại cho đúng")
    else:
        print("----- Hồ sơ -----")
        print("Mã:", ma)
        print("Tên:", ten)
        print("Phòng:", phong)
        print("-----------------")