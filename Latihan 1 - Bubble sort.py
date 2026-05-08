# Fungsi Bubble Sort

def bubble_sort(data):
    n = len(data)
    count = 0
    swap = 0

    for i in range(n):

        # Membandingkan elemen
        for j in range(0, n - i - 1):
            count += 1

            # Jika data kiri lebih besar, tukar
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swap += 1

    return data, count, swap


# =========================
# Pengujian 6 Elemen
# =========================
print("======Program Latihan 1 - Bubble sort======")
print("Nama : Yesa Ikbal Mauza")
print("Semester : 2\n")
data6 = [5, 2, 9, 1, 5, 6]

hasil6, langkah6, swap6 = bubble_sort(data6.copy())

print("=== Data 6 Elemen ===")
print("Data awal :", data6)
print("Hasil     :", hasil6)
print("Perbandingan :", langkah6)
print("Swap :", swap6)


# =========================
# Pengujian 10 Elemen
# =========================

data10 = [8, 3, 1, 7, 0, 10, 2, 5, 9, 4]

hasil10, langkah10, swap10 = bubble_sort(data10.copy())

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

hasil20, langkah20, swap20 = bubble_sort(data20.copy())

print("\n=== Data 20 Elemen ===")
print("Data awal :", data20)
print("Hasil     :", hasil20)
print("Perbandingan :", langkah20)
print("Swap :", swap20)