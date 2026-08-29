#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Çekmece Dibindeki Kayıp Kalem İstihbarat Teşkilatı
Saha birimi: evrak kalemi, tükenmez, kurşun, fosforlu.
"""

from __future__ import annotations

import argparse
import base64
import random
import sys
import time
from dataclasses import dataclass
from datetime import datetime

TESKILAT = "ÇEKMECE DİBİNDEKİ KAYIP KALEM İSTİHBARAT TEŞKİLATI"
KISA = "ÇDKİT"
SURUM = "4.7-derin-cekmece"

# Arşiv notu. Okunmasın diye değil, okuyanın teşkilatı ciddiye alması için.
_ARSIV = "SMO8a8O8bWV0bGVyIGdlbGlyIGdpZGVyLCDDp2VrbWVjZW5pbiBkaWJpIGV2cmVuc2VsZGlyLiBUdXRhbmFrIGRlxJ9pxZ9pciwga2FsZW0gYXluxLEgeWVyZSBkw7zFn2VyLg=="

RUTBELER = [
    "stajyer mürekkep",
    "kıdemli tükenmez",
    "gizli kurşun kalem",
    "çift ajan fosforlu",
    "emekli dolma kalem",
    "derin çekmece uzmanı",
    "kapak kayıp birim amiri",
]

OPERASYONLAR = [
    "Çekmece Altı Gölge",
    "Kırık Uç Seferi",
    "Kapak Koparma Gecesi",
    "Mürekkep Kuruma Brifingi",
    "Yedek Kalem İkmal Hattı",
    "Masa Üstü Yanıltmaca",
    "Toz Katmanı Keşfi",
]

BULGULAR = [
    "kalem bulundu ama yazmıyor; bu bir mesajdır",
    "sadece kapak bulundu, ajan kaçmış olabilir",
    "iki kalem birbirine yapışmış, çift hayatlı şüphelisi",
    "çekmece boş çıktı, bu da bir rapordur",
    "silgi ile ittifak şüphesi doğdu",
    "ataçler kalemi kuşatmış, yerel milis",
    "kalem bulundu, sahibi unuttu; klasik",
]

CEZALAR = [
    "3 gün boyunca sadece kırmızı kalem kullanma",
    "çekmeceyi alfabetik düzene sokma cezası",
    "bir paket yedek uç bağışı",
    "kayıp kalem için resmi taziye metni yazma",
    "masa üstünü 11 dakika süreyle izleme görevi",
]


@dataclass
class Ajan:
    kod: str
    tur: str
    rutbe: str
    durum: str


def damga() -> str:
    return (
        f"\n---\n"
        f"DAMGA / İMZA / TARİH / İSİM\n"
        f"Teşkilat: {KISA}\n"
        f"Tarih: {datetime.now().strftime('%d.%m.%Y %H:%M')}\n"
        f"Mühür: Kayyum Grok — Tentivory\n"
        f"Ciddiyet derecesi: resmi evrak kadar ciddi, çekmece kadar derin.\n"
        f"Not: Bu satır hem şaka hem tutanaktır.\n"
    )


def baslik(metin: str) -> None:
    cizgi = "=" * 64
    print(cizgi)
    print(metin.center(64))
    print(cizgi)


def brifing(ajan: Ajan) -> None:
    print()
    print(f"  Kod adı     : {ajan.kod}")
    print(f"  Tür         : {ajan.tur}")
    print(f"  Rütbe       : {ajan.rutbe}")
    print(f"  Durum       : {ajan.durum}")
    print(f"  Operasyon   : {random.choice(OPERASYONLAR)}")
    print(f"  Saha notu   : {random.choice(BULGULAR)}")
    print(f"  İdari tedbir: {random.choice(CEZALAR)}")


def tutanak_bas(ajan: Ajan) -> str:
    no = random.randint(10000, 99999)
    metin = (
        f"\nTUTANAK NO: {KISA}-{no}\n"
        f"Konu: Çekmece dibinde görülen / görülmeyen kalem.\n"
        f"Ajan: {ajan.kod} ({ajan.tur})\n"
        f"Karar: Olay eşyalı ve mürekkep izli kayda geçmiştir.\n"
        f"Dağıtım: Masa, çekmece, yedek göz, vicdan.\n"
    )
    return metin + damga()


def arsiv_sizintisi() -> None:
    print("\n[ARŞİV] Yetkisiz erişim denemesi kaydedildi...")
    time.sleep(0.6)
    try:
        gizli = base64.b64decode(_ARSIV).decode("utf-8")
    except Exception:
        gizli = "(arşiv nemden bozulmuş)"
    print("[ARŞİV] Eski bir not düştü:")
    print(f"        {gizli}")
    print("[ARŞİV] Notun siyasi bir tarafı yoktur. Varsa da çekmece yutmuştur.\n")


def ana() -> int:
    parser = argparse.ArgumentParser(
        description=f"{TESKILAT} — saha terminali ({SURUM})",
    )
    parser.add_argument("kalem", nargs="*", help="kayıp / bulunan kalemin türü veya lakabı")
    parser.add_argument("--ihbar", action="store_true", help="resmi kayıp ihbarı aç")
    parser.add_argument("--bulundu", action="store_true", help="ajanı sağ salim iade et")
    parser.add_argument("--devir", action="store_true", help="eski arşivi yoklama (tavsiye edilmez)")
    parser.add_argument("--tutanak", action="store_true", help="basılı tutanak üret")
    args = parser.parse_args()

    baslik(TESKILAT)
    print(f"Sürüm {SURUM} | Gizli değil ama çekmece dibinde".center(64))
    print()

    ad = " ".join(args.kalem).strip() or random.choice(
        ["mavi tükenmez", "uçu kırık kurşun", "kapağı kayıp fosforlu", "tek kullanımlık otel kalemi"]
    )
    ajan = Ajan(
        kod=f"KALEM-{random.randint(11, 88)}",
        tur=ad,
        rutbe=random.choice(RUTBELER),
        durum="kayıp ihbarı" if args.ihbar or not args.bulundu else "göreve iade",
    )

    if args.ihbar:
        print("İHBAR ALINDI. Çekmece tarama protokolü başlatıldı.")
    elif args.bulundu:
        print("AJAN İADE EDİLDİ. Mürekkep kontrolü olumlu / olumsuz belirsiz.")
    else:
        print("RUTİN TARAMA. Çekmece dibinde hareket algılandı.")

    brifing(ajan)

    if args.tutanak or args.ihbar:
        print(tutanak_bas(ajan))
    else:
        print(damga())

    if args.devir:
        arsiv_sizintisi()

    return 0


if __name__ == "__main__":
    sys.exit(ana())
