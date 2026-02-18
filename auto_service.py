import sqlite3, time

connect = sqlite3.connect("data_bases/AutoService.db")
cursor = connect.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS car(
               id INTEGER PRIMARY KEY,
               mark VARCHAR(255),
               model VARCHAR(255),
               year INTEGER,
               problem TEXT,
               status VARCHAR(255),
               date VARCHAR(255)
)""")


class Auto_Service:

    def add_car(self):
        mark = input("Mark? ")
        model = input("Model? ")
        year = int(input("Year? "))
        problem = input("Problem? ")

        cursor.execute("""INSERT INTO car(mark, model, year, problem, status, date)
                       VALUES(?, ?, ?, ?, ?, ?)""",
                       (mark,
                        model,
                        year,
                        problem,
                        "На обслуживании",
                        time.asctime())
                       )
        connect.commit()

        print("\nМашина успешно добавлена!\n")

    def update_car(self):
        cursor.execute("""SELECT id, mark, model, year FROM car""")
        cars = cursor.fetchall()

        for i in cars:
            print(f"ID: {i[0]}; Mark: {i[1]}; Model:{i[2]}; Year: {i[3]}")

        id_car = int(input("Choose id of car: "))

        print("\n1-Марка; 2-Модель; 3-Год выпуска; 4-Описание работы; 5-Статус обслуживания")
        choice = input("Что вы хотите изменить?\n ")

        if choice == '1':
            mark = input("Mark? ")
            cursor.execute("""UPDATE car SET mark = ? WHERE id = ?""", (mark, id_car))
            connect.commit()
        
        elif choice == '2':
            model = input("model? ")
            cursor.execute("""UPDATE car SET model = ? WHERE id = ?""", (model, id_car))
            connect.commit()

        elif choice == '3':
            year = int(input("year? "))
            cursor.execute("""UPDATE car SET year = ? WHERE id = ?""", (year, id_car))
            connect.commit()

        elif choice == '4':
            problem = input("problem? ")
            cursor.execute("""UPDATE car SET problem = ? WHERE id = ?""", (problem, id_car))
            connect.commit()

        elif choice == '5':
            ask_status = input("1-На обслуживании; 2-Готово\n")
            status = ""
            if ask_status == "2":
                status = "Готово"
            else:
                status = "На обслуживании"

            cursor.execute("""UPDATE car SET status = ? WHERE id = ?""", (status, id_car))
            connect.commit()

    def check_in(self):
        cursor.execute("""SELECT * FROM car WHERE status = ?""", ("На обслуживании",))
        cars = cursor.fetchall()

        for i in cars:
            print(f"ID: {i[0]}; Mark: {i[1]}; Model:{i[2]}; Year: {i[3]}; Problem: {i[4]}; Status: {i[5]}; Date: {i[6]}")

    def ready(self):
        cursor.execute("""SELECT * FROM car WHERE status = ?""", ("Готово",))
        cars = cursor.fetchall()

        for i in cars:
            print(f"ID: {i[0]}; Mark: {i[1]}; Model:{i[2]}; Year: {i[3]}; Problem: {i[4]}; Status: {i[5]}; Date: {i[6]}")

    def main(self):
        while True:
            print("1-Add; 2-Update; 3-Check_in; 4-Ready\n")
            ask = input("????????: ")

            if ask == '1':
                self.add_car()
            elif ask == '2':
                self.update_car()
            elif ask=='3':
                self.check_in()
            else:
                self.ready()

autoService = Auto_Service()
autoService.main()


connect.close()