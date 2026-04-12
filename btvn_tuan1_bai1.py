import random

def mix_arrays():
    try:
        n1 = int(input("Nhap so luong phan tu cho mang a: "))
        n2 = int(input("Nhap so luong phan tu cho mang b: "))

        mang_a = [random.randint(1, 100) for _ in range(n1)]
        mang_b = [random.randint(1, 100) for _ in range(n2)]

        print("-" * 30)
        print(f"Mang a: {mang_a}")
        print(f"Mang b: {mang_b}")
        print("-" * 30)
        res = []
        min_len = min(len(mang_a), len(mang_b))
        for i in range(min_len):
            res.append(min(mang_a[i], mang_b[i]))
        if len(mang_a) > len(mang_b):
            res.extend(mang_a[min_len:])
        elif len(mang_b) > len(mang_a):
            res.extend(mang_b[min_len:])

        print(f"Mang sau khi tron: {res}")

    except ValueError:
        print("Khong the thuc hien!")

mix_arrays()