from tahlil import faylni_oqish, statistika, kop_sozlar, soz_qidirish, palindromlar, hisobot_yozish

MENYU = (
    "1. Boshqa fayl ochish",
    "2. Umumiy statistika",
    "3. Eng ko'p uchragan so'zlar",
    "4. So'z qidirish",
    "5. Palindrom so'zlar",
    "6. Hisobotni faylga yozish",
    "0. Chiqish",
)


def menyuni_chiqar(fayl_nomi):
    print(f"\n=== MATN TAHLILCHISI ({fayl_nomi}) ===")
    for band in MENYU:
        print(band)


def qatorlarni_chiqar(qatorlar):
    for qator in qatorlar:
        print(qator)


def main():
    fayl_nomi = "matn.txt"
    matn = faylni_oqish(fayl_nomi)

    while True:
        menyuni_chiqar(fayl_nomi)
        tanlov = input("Tanlang: ").strip()

        match tanlov:
            case "1":
                yangi_nom = input("Fayl nomi: ").strip()
                yangi_matn = faylni_oqish(yangi_nom)
                if yangi_matn != "":
                    fayl_nomi = yangi_nom
                    matn = yangi_matn
            case "2":
                qatorlarni_chiqar(statistika(matn))
            case "3":
                qatorlarni_chiqar(kop_sozlar(matn))
            case "4":
                soz_qidirish(matn)
            case "5":
                palindromlar(matn)
            case "6":
                hisobot_yozish(fayl_nomi, matn)
            case "0":
                print("Xayr!")
                break
            case _:
                print("Bunday bo'lim yo'q.")


main()
