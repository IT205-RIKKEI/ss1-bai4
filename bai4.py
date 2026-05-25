ma_benh_nhan = input('Nhập vào mã bệnh nhân: ');
nhiet_do = float(input('Nhập vào nhiệt độ cơ thể: '));
nhip_tim = int(input('Nhập vào nhịp tim: '));

print('--- KẾT QUẢ CHUẨN HOÁ DỮ LIỆU ---');
print('Nhiệt độ cơ thể: ',nhiet_do,'độ C ');
print('Kiểu dữ liệu hệ thống ghi nhận: ',type(nhiet_do));
print('Nhịp tim: ',nhip_tim,'nhịp / phút');
print('Kiểu dữ liệu hệ thống ghi nhận: ',type(nhip_tim));
print('----------------------------');
print('Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!');