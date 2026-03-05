#логический тип данных
#операторы: условные,сравнения,логические

#Bool
# is_adult = True
# # time = "вечер"
# time = input("введите время суток : ")

#логические операторы
# print( 2 > 3 and 2 >= 1 )
#if/else
# if is_adult:
#     print("можно приступать к работе")
# else:
#     print("нельзя приступать к работе")
# if time == "утро" or time == "morning":
#     print("доброе утро")
# elif time == "день" or time == "day":
#     print("доброе день")
# elif time == "вечер" or time == "evening":
#     print("добрый вечер")
# else:
#     print("здрасте")


vvod_vozrast = input("Введите возраст (только целые числа): ")
if vvod_vozrast.isdigit():
    age = int(vvod_vozrast)
    if age < 1 or age > 120:
        print("vvedi korrektnoye znachenie")
    else:
        if age >= 18:
            print("совершеннолетний")
        else:
            print("несовершеннолетний")
        if age < 18:
            print("несовершенолетний))")
        elif 18 <= age <= 30:
            print("молодой")
        elif 31 <= age <=50:
            print("средний")
        else:
            print("старый")
            
else:
    print("вводите только целые числа")
