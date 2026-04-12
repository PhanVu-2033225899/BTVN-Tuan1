import numpy as np

def tong_tam_giac_tren_phu(a, n):
    tong = 0
    for i in range(n):
        for j in range(n):
            if i + j <= n - 1:
                tong += a[i][j]
    return tong

def am_thanh_tri_tuyet_doi(a, m, n):
    for i in range(m):
        for j in range(n):
            if a[i][j] < 0:
                a[i][j] = abs(a[i][j])
    return a

def thay_chan_bang_x(a, m, n, x):
    for i in range(m):
        for j in range(n):
            if a[i][j] % 2 == 0:
                a[i][j] = x
    return a

def kiem_tra_toan_chan(a, m, n):
    for i in range(m):
        for j in range(n):
            if a[i][j] % 2 != 0:
                return False
    return True

def kiem_tra_doi_xung(a, n):
    for i in range(n):
        for j in range(i + 1, n): # Chỉ cần kiểm tra 1 nửa ma trận
            if a[i][j] != a[j][i]:
                return False
    return True


matrix = [
    [1, -2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
m, n = 3, 3

print("Ma tran ban dau:")
for row in matrix: print(row)

# Câu a
print(f"\n- Tong tam giac tren duong cheo phu: {tong_tam_giac_tren_phu(matrix, n)}")

# Câu d
print(f"- Ma tran co toan chan khong? {kiem_tra_toan_chan(matrix, m, n)}")

# Câu e
print(f"- Ma tran co doi xung khong? {kiem_tra_doi_xung(matrix, n)}")

# Câu b
matrix_abs = am_thanh_tri_tuyet_doi([row[:] for row in matrix], m, n) # Copy để ko đổi ma trận gốc
print("\n- Ma tran sau khi tri tuyet doi hoa:")
for row in matrix_abs: print(row)

# Câu c
x = 99
matrix_replaced = thay_chan_bang_x([row[:] for row in matrix], m, n, x)
print(f"\n- Ma tran sau khi thay so chan bang {x}:")
for row in matrix_replaced: print(row)