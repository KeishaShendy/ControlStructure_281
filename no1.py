# Program untuk mengevaluasi kinerja siswa
# Meminta input persentase nilai dari pengguna
persen = float(input("Masukkan persentase nilai siswa: "))
# Mengevaluasi performa berdasarkan rentang nilai
if persen >= 90:
    print("Excellent Performance")
elif persen >= 80:
    print("Very Good Performance")
elif persen >= 70:
    print("Good Performance")
elif persen >= 60:
    print("Average Performance")
else:
    print("Poor Performance")
