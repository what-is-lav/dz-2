day = int(input("введите день рождения: "))
month = int(input("введите месяц рождения: "))
if month < 1 or month > 12:
    print("введите корректный месяц :")
elif day < 1 or day > 31:
    print("введите корректный день :")
elif month == 2 and day > 28:
    print("в феврале 28 дней")
elif month == 4 and day > 30 or month == 6 and day > 30 or month == 9 and day > 30 or month == 11 and day > 30:
    print("в этом месяце не больше 30 дней")
else:
    if day >= 21 and month == 3 or day <= 20 and month == 4:
        print("вы овен")
    elif day >= 21 and month == 4 or day <= 21 and month == 5:
        print("вы телец")
    elif day >= 22 and month == 5 or day <= 21 and month == 6:
        print("вы близнецы")
    elif day >= 22 and month == 6 or day <= 22 and month == 7:
        print("вы рак")
    elif day >= 23 and month == 7 or day <= 21 and month == 8:
        print("вы лев")
    elif day >= 22 and month == 8 or day <= 23 and month == 9:
        print("вы дева")
    elif day >= 24 and month == 9 or day <= 23 and month == 10:
        print("вы весы")
    elif day >= 24 and month == 10 or day <= 22 and month == 11:
        print("вы скорпион")
    elif day >= 23 and month == 11 or day <= 22 and month == 12:
        print("вы стрелец")
    elif day >= 23 and month == 12 or day <= 20 and month == 1:
        print("вы козерог")
    elif day >= 21 and month == 1 or day <= 19 and month == 2:
        print("вы водолей")
    elif day >= 20 and month == 2 or day <= 20 and month == 3:
        print("вы рыбы")#