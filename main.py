from utils import message,print_ilan,main_menu,odaCtrl
from database import DataBase

db = DataBase()
db.uploadData()

while(True):
    choice = main_menu()

    if choice == 1:
        print_ilan(db.filterData())
        message()
    elif choice == 2:
        control = False
        while(control == False):
            OdaTipi = input("Lütfen Hangi Oda Tipini Listelemek İstediğiniz Giriniz: ")
            control = odaCtrl(OdaTipi)
            if control :
                print_ilan(db.filterData(oda=OdaTipi))
        message()
    elif choice == 3:
        while(True):
            SıralamaTipi = input("Lütfen Azalan Fiyata mı? Artan Fiyata mı? Göre Listelemek İstediğinizi Seçin: ")
            siralama = SıralamaTipi.strip().lower()

            if siralama in ["azalan", "azalan fiyat"]:
                print_ilan(db.filterData(sort_order="DESC"))
            elif siralama in ["artan", "artan fiyat"]:
                print_ilan(db.filterData(sort_order="ASC"))
            else:
                print("\nHatalı giriş!\n")

    elif choice == 4:
        print("Çıkış Yapılıyor Yine Bekleriz... :)")
        break