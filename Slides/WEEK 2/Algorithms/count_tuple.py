def tim_trigram_lap_nhieu_nhat(mat_ma):
    """
    Tìm bộ ba ký tự (trigram) liên tiếp lặp lại nhiều nhất trong chuỗi.
    """
    # Loại bỏ khoảng trắng và chuyển về chữ hoa (nếu cần)
    chuoi = mat_ma.replace(" ", "").upper()
    
    # Khởi tạo từ điển để lưu trữ tần suất của các trigram
    tan_suat_trigram = {}
    
    # Lặp qua chuỗi để trích xuất tất cả các bộ 3 ký tự liên tiếp
    # Dừng lại ở ký tự thứ 3 từ cuối chuỗi
    for i in range(len(chuoi) - 2):
        trigram = chuoi[i:i+3]
        
        # Cập nhật số lần xuất hiện của trigram
        if trigram in tan_suat_trigram:
            tan_suat_trigram[trigram] += 1
        else:
            tan_suat_trigram[trigram] = 1
            
    # Tìm trigram có tần suất cao nhất
    bo_3_nhieu_nhat = None
    so_lan_lap = 0
    
    for trigram, so_lan in tan_suat_trigram.items():
        if so_lan > so_lan_lap:
            so_lan_lap = so_lan
            bo_3_nhieu_nhat = trigram
        # Xử lý trường hợp có nhiều trigram lặp lại cùng số lần tối đa
        elif so_lan == so_lan_lap:
            if bo_3_nhieu_nhat is None: # Trường hợp khởi tạo
                 bo_3_nhieu_nhat = trigram
            # Để đơn giản, chỉ lấy bộ 3 đầu tiên tìm thấy đạt tần suất tối đa

    # Lọc ra tất cả các trigram có tần suất tối đa
    ket_qua = {
        trigram: so_lan for trigram, so_lan in tan_suat_trigram.items() 
        if so_lan == so_lan_lap and so_lan > 1
    }
    
    return ket_qua, so_lan_lap

# Dữ liệu đầu vào
chuoi_mat_ma = "AWVLIQIQVTQOSQOELGCVIIQWDLCUQEEOENNWWOAOLTDNUQTGAWTSMDOQTLAOQSDCHPQQIQDQQTQOOTUDBNIQHBHHTDUTEETFDUEAUMORESQEQEMLTMETIRECLICAIQATUNQRALTENEINRKG"

# Thực thi hàm
trigram_lap_lai, so_lan = tim_trigram_lap_nhieu_nhat(chuoi_mat_ma)

# Hiển thị kết quả
print(f"Chuỗi mật mã: {chuoi_mat_ma}")
print("-" * 50)

if so_lan > 0:
    print(f"top3 ({so_lan} ):")
    # In ra tất cả các bộ 3 có tần suất tối đa
    for trigram, count in trigram_lap_lai.items():
        print(f"- '{trigram}'")
else:
    print("K")
