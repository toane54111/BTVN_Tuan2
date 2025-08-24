def in_mon_no(ma_sv):
    bang_diem = {
        1112233: {'Tin ky thuat': 9.2, 'An toan dien': 8.9, 'The duc': 4.1},
        1112244: {'Tin ky thuat': 3.7, 'The duc': 9.0}
    }
    
    if ma_sv not in bang_diem:
        print(f"Mã sinh viên {ma_sv} không tồn tại!")
        return
    
    diem_sv = bang_diem[ma_sv]
    mon_no = {}
    for mon, diem in diem_sv.items():  
        if diem < 5:
            mon_no[mon] = diem 
    
    if mon_no:
        print(f"Sinh viên {ma_sv} có {len(mon_no)} môn nợ:")
        for mon, diem in mon_no.items():
            print(f"- {mon}: {diem} điểm")
    else:
        print(f"Sinh viên {ma_sv} không có môn nào nợ!")

ma_sv = int(input("Nhập mã SV: "))
in_mon_no(ma_sv)