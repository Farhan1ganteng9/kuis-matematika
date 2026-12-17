"""Kuis Matematika CLI.

Program sederhana yang memberi soal hitung acak
(penjumlahan, pengurangan, perkalian, pembagian)
dan menghitung skor jawaban yang benar.
"""

import random


def buat_soal():
    """Buat satu soal acak, kembalikan (teks_soal, jawaban_benar)."""
    operasi = random.choice(["+", "-", "*", "/"])

    if operasi == "/":
        # Pembagian dibuat habis dibagi supaya jawaban bulat.
        jawaban = random.randint(2, 12)
        pembagi = random.randint(2, 12)
        a = jawaban * pembagi
        return f"{a} / {pembagi}", jawaban

    a = random.randint(2, 50)
    b = random.randint(2, 50)

    if operasi == "+":
        return f"{a} + {b}", a + b
    if operasi == "-":
        # Hasil tidak negatif: angka besar dikurangi angka kecil.
        besar, kecil = max(a, b), min(a, b)
        return f"{besar} - {kecil}", besar - kecil
    # Perkalian memakai angka lebih kecil agar tidak terlalu sulit.
    a = random.randint(2, 12)
    b = random.randint(2, 12)
    return f"{a} * {b}", a * b


def main():
    print("=== Kuis Matematika ===")
    print("Jawab 10 soal berikut. Ketik 'q' untuk berhenti.\n")

    skor = 0
    total = 10

    for nomor in range(1, total + 1):
        soal, jawaban_benar = buat_soal()
        masukan = input(f"Soal {nomor}/{total}: {soal} = ").strip()

        if masukan.lower() == "q":
            print("Kuis dihentikan.")
            total = nomor - 1
            break

        try:
            jawaban = int(masukan)
        except ValueError:
            print(f"Jawaban harus angka. Jawaban benar: {jawaban_benar}")
            continue

        if jawaban == jawaban_benar:
            print("Benar!")
            skor += 1
        else:
            print(f"Salah. Jawaban benar: {jawaban_benar}")

    if total > 0:
        print(f"\nSkor akhir: {skor} dari {total} soal benar.")
    else:
        print("\nBelum ada soal yang dijawab.")


if __name__ == "__main__":
    main()
