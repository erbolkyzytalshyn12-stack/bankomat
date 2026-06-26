class kaspi_bank:
    def __init__(self, client, client_id, pin, balance=0):
        self.client = client
        self.client_id = client_id
        self.pin = pin
        self.balance = balance
        self.clients = {}
        self.has_credit = False

    def check_pin(self):
        pincod=int(input("введите пин код "))
        return pincod==self.pin

    def change_name(self):
        new_name=input("Введите новое имя ")
        self.client=new_name
        print("имя успешно изменено")

    def credit(self):
            amount = int(input("сколько вам нужно денег? "))
            self.balance += amount
            self.has_credit = True
            print(f"кредит одобрен,ваш текущий баланс {self.balance} tenge ")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Баланс пополнен на {amount},Текущий баланс {self.balance}")
        else:
            print("сумма пополнения должна быть больше 0")


    def withdraw(self, amount):
        if amount > 500:
            print("нельзя снять больше 500 за одну операцтю")
        elif amount > self.balance:
            print("недостаточно средств ")
        else:
            self.balance -= amount
            print(f"снято {amount}")
            print(f"остаток {self.balance}")


def interface():
    client_a = None

    while True:
        print("--- Меню Kaspi ---\n1. Добавить клиента\n2. Взять кредит\n3. Депозит\n4. Снять деньги\n5. Изменить имя\n6. Выйти")
        choice = input("Выберите действие: ")
        if choice == "1":
            name = input("введите имя: ")
            client_id = int(input("введите айди: "))
            pin=int(input("Создайте пинкод: "))
            client_a = kaspi_bank(name, client_id, pin)
            print(f"Клиент {name} успешно зарегистрирован в систему Kaspi")

        elif choice == "2":
            if client_a is not None:
                if client_a.check_pin():
                    client_a.credit()
                else:
                    print("Неверный пинкод \n")
            else:
                print("сначала создайте клиента ")

        elif choice == "3":
            if client_a is not None:
                if client_a.check_pin():
                    amount = int(input("Введите сумму "))
                    client_a.deposit(amount)
                else:
                    print("Неверный пинкод \n")
            else:
                print("сначала создайте клиента ")

        elif choice == "4":
            if client_a is not None:
                if client_a.check_pin():
                    amount=int(input("Введите сумму снятия "))
                    client_a.withdraw(amount)
                else:
                    print("Неверный пинкод \n")
            else:
                print("сначала создайте клиента ")

        elif choice == "5":
            if client_a is not None:
                if client_a.check_pin():
                    client_a.change_name()
                else:
                    print("Неверный пинкод \n")
            else:
                print("сначала создайте клиента ")
        elif choice == "6":
            print("пока")
            break

        else:
            print("неверный выбор")


interface()