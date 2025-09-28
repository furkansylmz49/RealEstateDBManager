from dotenv import load_dotenv
import pandas as pd
import os
import pymysql

class DataBase:
    def __init__(self):
        load_dotenv(".env")
        self.conn = pymysql.connect(
            host=os.getenv("MYSQL_HOST"),
            user=os.getenv("MYSQL_USER"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DATABASE")
        )
        self.cursor = self.conn.cursor()
        print("Veritabanına başarıyla bağlanıldı!")

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Emlak (
            id INT,
            baslık VARCHAR(50),
            fiyat INT,
            oda VARCHAR(50),
            m2 INT
        );
        """)

        self.conn.commit()

    def uploadData(self):
        df = pd.read_excel("EmlakData.xlsx")

        for index, row in df.iterrows():
            item = (row['ID'],row['Başlık'],row['Fiyat (TL)'],row['Oda'],row['Metrekare'])

            self.cursor.execute("SELECT * FROM Emlak WHERE id = %s", (item[0],))
            test = self.cursor.fetchall()
            if not test:
                sql = "INSERT INTO Emlak (id, baslık, fiyat, oda, m2) VALUES (%s,%s,%s,%s,%s)"
                params = item
                self.cursor.execute(sql, params)
                self.conn.commit()

    def filterData(self, oda=None, sort_order=None):
        query = "SELECT * FROM Emlak "

        if oda:
            conditions = f"oda = '{oda}'"
            query += "WHERE " + conditions
        elif sort_order:
                query += f"ORDER BY fiyat {sort_order}"

        self.cursor.execute(query)
        items = self.cursor.fetchall()
        return items






