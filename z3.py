#сист брони ввод номер номера категория статус (пус/непустой) цену колво суток считаем стоимость за срок
#  несколько можно  всё в файл с указ номера дней цены стоим

s = [False, False, False, False, False, False, False, False, False, False]
with open('otel.txt', 'w', encoding = 'UTF-8') as otel:
    a = int(input("Сколько номеров надо?(у нас 10-местный отель): "))
    total = 0
    for i in range(a):
        n = int(input("Ведите номер: "))
        otel.write("Номер: " + str(n))
        k = str(input("Введите категорию: "))
        otel.write("\nКатегория: " + k)
        c = int(input("Введите цену: "))
        otel.write("\nЦена(руб/сут): " + str(c))
        d = int(input("Введите кол-во дней: "))
        otel.write("\nКол-во дней: " + str(d))
        sum = c * d
        total += sum
        otel.write("\nСумма за номер: " + str(sum))
        print(f"Сумма за номер: {sum}")
        s[n-1] = True
        if s[n-1] == False:
            print("Статус номера: пуст")
            otel.write("\nСтатус номера: пуст")
        else:
            print("Статус номера: занят")
            otel.write("\nСтатус номера: занят")
    print(f"Всего: {total}")
    otel.write("\nВсего: " + str(total))
    print(s)