from pprint import pprint
import time
import random
products = [
    {"id": 1, "name": "Milk", "price": 300},
    {"id": 2, "name": "Bread", "price": 150}
]
def add_product(id, product, price):
    products.append({"id": id, "name": product, "price": price})

def show_products():
    n = 1
    for i in products:
        print(f"{n}. {i["name"]} - {i["price"]} тенге. ID: {i["id"]}")
        n +=1

def update_price(id, new_price):
    for i in products:
        if i["id"] == id:
            i["price"] = new_price
            print("Updated price")
            return
    print("Not found")

def delete_product(id):
    for i in products:
        if i["id"] == id:
            products.remove(i)
            print("Deleted product")

def find_product(name):
    for i in products:
        if i["name"] == name:
            print(i)
            return
    print("Not found")

def total_price():
    sum = 0
    for i in products:
        sum += i["price"]
    print(f"Total price: {sum}")

turn = True
while turn:
    time.sleep(1)
    print("1 - добавить товар\n2 - показать всё\n3 - изменить цену\n4 - удалить товар\n5 - выйти")
    time.sleep(1)
    a = int(input("Что хотите сделать? "))
    if a == 1:
        time.sleep(1)
        b = input("Что хотите добавить? ")
        c = int(input("Выберите сколько оно будет стоить: "))
        h = int(input("ID: "))
        add_product(h, b, c)
        time.sleep(1)
        print(f" список добавлен {b}")
    elif a == 2:
        show_products()
    elif a == 3:
        time.sleep(1)
        e = int(input("Найдите айди продукта: "))
        f = int(input("Добавьте новую цену для продукта: "))
        update_price(e, f)
    elif a == 4:
        time.sleep(1)
        e = int(input("Выберите айди продукта который хотите удалить: "))
        delete_product(e)
    elif a == 5:
        print("Отключение...")
        time.sleep(1)
        print("Программа закончена")
        turn = False
    else:
        time.sleep(1)
        print("Ошибка в системе, попробуйте заново!!!!!")