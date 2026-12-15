HISOBOT_FAYLI = "hisobot.txt"
UNLILAR = {"a", "e", "i", "o", "u"}
GAP_BELGILARI = (".", "!", "?")
TUTUQLAR = ("‘", "’", "ʻ", "ʼ", "`")
TINISH_BELGILARI = ".,!?;:()[]\"'«»“”-–—"


def faylni_oqish(fayl_nomi):
    try:
        with open(fayl_nomi, "r", encoding="utf-8") as fayl:
            matn = fayl.read()
    except FileNotFoundError:
        print("Bunday fayl topilmadi.")
        return ""
    except (OSError, UnicodeDecodeError):
        print("Bu faylni o'qib bo'lmadi.")
        return ""

    if matn.strip() == "":
        print("Fayl bo'sh.")
        return ""
    print(f"{fayl_nomi} ochildi.")
    return matn


def tutuqni_almashtir(matn):
    for belgi in TUTUQLAR:
        matn = matn.replace(belgi, "'")
    return matn


def sozlarga_ajrat(matn):
    sozlar = []
    for soz in tutuqni_almashtir(matn).lower().split():
        toza = soz.strip(TINISH_BELGILARI)
        if toza != "":
            sozlar.append(toza)
    return sozlar


def gaplar_soni(matn):
    soni = 0
    for soz in matn.split():
        if soz.endswith(GAP_BELGILARI):
            soni += 1
    return soni


def unlilar_soni(matn):
    soni = 0
    for harf in matn.lower():
        if harf in UNLILAR:
            soni += 1
    return soni


def eng_uzun_soz(sozlar):
    uzun = ""
    for soz in sozlar:
        if len(soz) > len(uzun):
            uzun = soz
    return uzun


def statistika(matn):
    sozlar = sozlarga_ajrat(matn)
    return [
        f"Belgilar: {len(matn)}",
        f"Unli harflar: {unlilar_soni(matn)}",
        f"So'zlar: {len(sozlar)}",
        f"Takrorlanmas so'zlar: {len(set(sozlar))}",
        f"Gaplar: {gaplar_soni(matn)}",
        f"Eng uzun so'z: {eng_uzun_soz(sozlar)}",
    ]


def kop_sozlar(matn):
    sanoq = {}
    for soz in sozlarga_ajrat(matn):
        sanoq[soz] = sanoq.get(soz, 0) + 1

    juftliklar = []
    for soz, soni in sanoq.items():
        juftliklar.append((soni, soz))
    juftliklar.sort(reverse=True)

    qatorlar = []
    for soni, soz in juftliklar[:5]:
        qatorlar.append(f"{soz:<15} {soni} marta")
    return qatorlar


def soz_qidirish(matn):
    qidirilgan = tutuqni_almashtir(input("So'z: ")).strip().lower()
    if qidirilgan == "":
        print("So'z kiritilmadi.")
        return

    topildi = 0
    for raqam, qator in enumerate(matn.split("\n"), 1):
        if qidirilgan in tutuqni_almashtir(qator).lower():
            print(f"{raqam}-qator: {qator}")
            topildi += 1
    print(f"{topildi} ta qatorda topildi.")


def palindromlar(matn):
    topilganlar = set()
    for soz in sozlarga_ajrat(matn):
        if len(soz) > 2 and soz == soz[::-1]:
            topilganlar.add(soz)

    if len(topilganlar) == 0:
        print("Palindrom so'zlar yo'q.")
    else:
        print(", ".join(sorted(topilganlar)))


def hisobot_yozish(fayl_nomi, matn):
    with open(HISOBOT_FAYLI, "w", encoding="utf-8") as fayl:
        fayl.write(f"HISOBOT: {fayl_nomi}\n\n")
        for qator in statistika(matn):
            fayl.write(qator + "\n")
        fayl.write("\nEng ko'p uchragan so'zlar:\n")
        for qator in kop_sozlar(matn):
            fayl.write(qator + "\n")
    print(f"Hisobot {HISOBOT_FAYLI} fayliga yozildi.")
