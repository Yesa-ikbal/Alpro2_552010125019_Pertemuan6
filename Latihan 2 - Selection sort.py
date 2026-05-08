# Fungsi Selection Sort

def selection_sort(data):
    n = len(data)
    count = 0
    swap = 0

    # Perulangan utama
    for i in range(n):
        min_index = i

        # Mencari nilai terkecil
        for j in range(i + 1, n):
            count += 1

            # Jika ditemukan nilai lebih kecil
            if data[j] < data[min_index]:
                min_index = j

        # Menukar posisi data
        if min_index != i:
            data[i], data[min_index] = data[min_index], data[i]
            swap += 1

    return data, count, swap


# =========================
# Pengujian 6 Elemen
# =========================
print("======Program Latihan 2 - Selection sort======")
print("Nama : Yesa Ikbal Mauza")
print("Semester : 2")

data6 = [5, 2, 9, 1, 5, 6]

hasil6, langkah6, swap6 = selection_sort(data6.copy())

print("=== Data 6 Elemen ===")
print("Data awal :", data6)
print("Hasil     :", hasil6)
print("Perbandingan :", langkah6)
print("Swap :", swap6)


# =========================
# Pengujian 10 Elemen
# =========================

data10 = [8, 3, 1, 7, 0, 10, 2, 5, 9, 4]

hasil10, langkah10, swap10 = selection_sort(data10.copy())

print("\n=== Data 10 Elemen ===")
print("Data awal :", data10)
print("Hasil     :", hasil10)
print("Perbandingan :", langkah10)
print("Swap :", swap10)


# =========================
# Pengujian 20 Elemen
# =========================

data20 = [20, 1, 15, 3, 9, 8, 12, 7, 5, 18,
          2, 11, 6, 14, 4, 10, 13, 16, 19, 17]

hasil20, langkah20, swap20 = selection_sort(data20.copy())

print("\n=== Data 20 Elemen ===")
print("Data awal :", data20)
print("Hasil     :", hasil20)
print("Perbandingan :", langkah20)
print("Swap :", swap20)