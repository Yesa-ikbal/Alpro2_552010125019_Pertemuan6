# Fungsi Insertion Sort

def insertion_sort(data):
    count = 0
    swap = 0

    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        # Membandingkan dan menggeser data
        while j >= 0 and data[j] > key:
            count += 1

            data[j + 1] = data[j]
            j -= 1
            swap += 1

        data[j + 1] = key

    return data, count, swap


# =========================
# Data Acak
# =========================
print("======Program Challenge - Uji data terurut dan tidak pada insertion sort======")
print("Nama : Yesa Ikbal Mauza")
print("Semester : 2\n")
data_acak = [9, 3, 7, 1, 5, 8, 2, 6, 4]

hasil1, langkah1, swap1 = insertion_sort(data_acak.copy())

print("=== Data Acak ===")
print("Data awal :", data_acak)
print("Hasil     :", hasil1)
print("Perbandingan :", langkah1)
print("Swap :", swap1)


# =========================
# Data Hampir Terurut
# =========================

data_hampir = [1, 2, 3, 4, 6, 5, 7, 8, 9]

hasil2, langkah2, swap2 = insertion_sort(data_hampir.copy())

print("\n=== Data Hampir Terurut ===")
print("Data awal :", data_hampir)
print("Hasil     :", hasil2)
print("Perbandingan :", langkah2)
print("Swap :", swap2)