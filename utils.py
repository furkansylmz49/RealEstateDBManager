import re

def print_ilan(DataList):
    for item in DataList:
        print(f"ID: {item[0]} | Başlık: {item[1]} | Fiyat: {item[2]} | Oda Sayısı: {item[3]} | MetreKare: {item[4]}")

def main_menu():
    actions = ["Tüm ürünleri listele","Oda tipine göre filitrele","Fiyata Göre Sırala","Çıkış"]
    while(True):
        print("======Emlak Verileri Filitreleme Menüsü======")
        for index,item in enumerate(actions, start=1):
            print(f"\t{index} -> {item}")
        print()

        try:
            choice = int(input("Lütfen Seçiminizi Giriniz: "))
            if 1 <= choice <=4:
                print(f"{actions[choice-1]} Seçildi Yönlendiriliyorsunuz...\n")
                return choice
            else:
                print("\nHatalı Giriş! Lütfen Tekrar Deneyiniz\n")
        except ValueError:
            print("\nHatalı Giriş! Lütfen Tekrar Deneyiniz\n")

def message():
    print("\nİşleminiz Tamamlamıştır Ana Menüye Yönlendiriliyorsunuz...\n")

def odaCtrl(OdaTipi):
    result = re.search(r"^\d\+\d$",OdaTipi)
    if result:
        return True
    else:
        print("\nLütfen Kurallara Uygun Şekilde Oda Tipini Girelim\n")
        return False

