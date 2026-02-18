import sqlite3

connect = sqlite3.connect("data_bases/ABank.db")
cursor = connect.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS client(
               id INTEGER PRIMARY KEY,
               full_name VARCHAR(255),
               age INTEGER,
               email VARCHAR(255),
               bio TEXT,
               balance INTEGER,
               wallet_id VARCHAR(16)
)""")

class ABank:

    wallet_id = ''

    def registration(self, full_name, age, email, bio):
        import random
        while True:
            for i in range(16):
                ran = random.randint(1, 9)
                self.wallet_id += str(ran)

            cursor.execute(f"""SELECT wallet_id FROM client WHERE wallet_id = {self.wallet_id}""")
            data = cursor.fetchall()

            if data == []:
                break
            else:
                self.wallet_id = ''
                continue

        cursor.execute(f"""INSERT INTO client(full_name, age, email, bio, balance, wallet_id) VALUES(?, ?, ?, ?, ?, ?)""", (full_name, age, email, bio, 100, self.wallet_id))
        connect.commit()

        print()
        print("*" * 30)
        print(f"Уважаемый {full_name}, вы успешно прошли регистрацию!")
        print("*" * 30)
        print()


    def main(self):
        while True:
            ask = input("1-About Bank; 2-Registration; 3-Replenishment; 4-Withdraw; 5-Bye-Bye\n\n-> ")

            if ask == '1':
                print()
                print("=" * 100)
                print("""Банк «Айгерим» – современный и надежный финансовый партнер, созданный для удобства клиентов.
Мы предлагаем:
-быстрые и безопасные переводы;
-выгодные депозиты;
-онлайн-банк с круглосуточным доступом;
-персональное обслуживание для каждого клиента.

Наша цель – быть ближе к людям и помогать достигать финансовых целей уверенно и безопасно.""")
                print("=" * 100)
                print()

            elif ask == '2':
                print()
                print("=" * 30)
                full_name = input("Ваше полное имя? ")
                age = int(input("Ваш возраст? "))
                email = input("Ваш email? ")
                if "@gmail.com" not in email:
                    email += "@gmail.com"
                bio = input("Напишите о себе? ")
                print("=" * 30)
                
                if age >= 16:
                    self.registration(full_name, age, email, bio)
                else:
                    print("Вход до 16 лет запрещен!")
                    break

            elif ask == '3':
                pass

            elif ask == '4':
                pass

            elif ask == '5':
                print()
                print("=" * 100)
                print("Bye-Bye")
                print("=" * 100)
                print()
                break

            else:
                print()
                print("=" * 100)
                print("\/" * 14)
                print("=" * 100)
                print()


bank = ABank()
bank.main()