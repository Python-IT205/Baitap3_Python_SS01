# Kiểu dữ liệu đầu vào str đầu ra mong muốn là str
# cách xử lí là ép kiểu nó và dùng ramdom để ra các mã bệnh nhân random dùng import random và input
import random

name = input("Nhập tên bệnh nhân: ")
maBN = random.randint(100,999)
clinic = input("Phòng khám: ")

print(f"Tên bệnh nhân: {name}")
print(f"Mã bệnh nhân: {maBN}")
print(f"Phòng khám: {clinic}")