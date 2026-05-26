""" 
    PHÂN TÍCH LỖI
        + LÝ DO 
        - VÌ transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu?
        + VÌ STRIP() SẼ CHỈ TẠO RA BẢN SAO CỦA PHẦN TỬ KHI XÓA XONG CHỨ KHÔNG PHẢI LÀ SỬA XÓA PHẦN 
        TỬ TRỐNG TRỰC
        + Chuỗi giao dịch thực tế được phân tách bằng ký tự " | " 
        + Vì sao transaction.split("-") sai vì nó sẽ tách ở chỗ nào có ký tự
        là "-" nên khi dùng như thế nó sẽ lấy sai phần mình cần lấy
        
        + SAU KHI TÁCH BẰNG SAI DILIMITER, DỮ LIỆU TRONG PART BỊ LỆCH 
            NÓ SẼ CHỈ LẤY 2 PHẦN TỬ Ở TRONG MẢNG
                + PHẦN ĐẦU:   nguyEN vAn a | PYTHON
                + PHẦN SAU:   01 | 15000000 | paid  
            => NÓ KHÔNG PHẢI LÀ LỆCH NÓ LỆCH CẢ CỤM :Đ
        + SAU KHI SPLIT() THÌ SẼ CÓ PHẦN TỬ CÓ KHOẢNG TRẮNG GIỮA 2 ĐẦU NÊN TA
        NÊN PHẢI XÓA KHOẢNG ẤY ĐI ĐỂ XÁC ĐỊNH CHÍNH XÁC HƠN
        + VÌ KHI PHẢI CHUYỂN TỪ CHUỖI SANG SỐ TRƯỚC KHI TA ĐỊNH DẠNG TIỀN LẠI
        => KHI IN RA THÌ TA VẪN CHƯA PHÂN CÁCH SỐ HÀNG NGHÌN BẰNG DẤU PHẨY
        PHẢI CHUYỂN SANG SỐ TRƯỚC RỒI ĐỊNH DẠNG SAU
        
        VIẾT LẠI SOURCE CODE 
    
"""

transaction = "    nguyEN vAn a | PYTHON-01 | 15000000 | paid   "

parts = transaction.strip().split(" | ")

student_name = parts[0].title()
course_code = parts[1]
amount = f"{float(parts[2]):,}"
status = parts[3].upper()
print()
print(
    f"Học viên: {student_name} \n"
    f"Khóa học: {course_code} \n"
    f"Số tiền: {amount} VND \n"
    f"Trạng thái: {status}"
)
print()