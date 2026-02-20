#########################
## -= Program Kamus =- ##
##     By Abiyasa      ##
#########################
import time

print('-'*5, 'Kamus Meme', '-'*5)

meme_dict = {
    "CRINGE": "Sesuatu yang sangat aneh atau memalukan",
    "LOL": "Tanggapan umum terhadap sesuatu yang lucu",
    "ROFL": "Tanggapan terhadap lelucon",
    "SHEESH": "Sedikit ketidaksetujuan",
    "CREEPY": "Menakutkan, tidak menyenangkan",
    "AGGRO": "Untuk menjadi agresif/marah"
}

for i in range(5):
    word = input("Ketik kata yang tidak Kamu mengerti (SEMUA HURUF KAPITAL): ")
    if word in meme_dict.keys():
        print(' ')
        time.sleep(.5)
        print(word, "-", meme_dict[word])
        time.sleep(1)
        print(' ')
    else:
        print(' ')
        time.sleep(.5)
        print("Kata tidak ditemukan")
        time.sleep(1)
        print(' ')
