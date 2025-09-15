banyak_mata_kuliah = int(input('banyak mata kuliah : '))
daftar_nilai = []
total_nilai = 0
total_sks =  0
for i in range (banyak_mata_kuliah):
    mata_kuliah = input('mata kuliah : ')
    sks = int(input('sks : '))
    nilai_angka = int(input('nilai angka (0-4): '))
    bobot_nilai = sks * nilai_angka
    daftar_nilai.append(
        (mata_kuliah,sks,nilai_angka, bobot_nilai)
    )

    total_nilai = total_nilai + bobot_nilai
    total_sks = total_sks + sks

ip = total_nilai/total_sks
print('=========================================') #print("="*73)
print('|Mata Kuliah| SKS | NIlai | Bobot Nilai |')
print('=========================================')
for item in daftar_nilai:
    print('|' , item [0] , '|' , item [1],'|', item [2] , '|', item[3], '|')
    print(f"| {item[0]:^20} | {item[1]:10} | {item[2]:20} | {item[3]:20}|")
print('=========================================')
print('total nilai : ',total_nilai)
print('total sks', total_sks)
print("IP : ", ip)