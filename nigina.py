def Tashpulatova(x):

    if x == 0:
      print("нулевое число")
    
    elif x > 0:
        sign = "положительное"
    elif x < 0:
        sign = "отрицательное"

    if x % 2 == 0:
        parity = " четное"
    else:
        parity = " нечетное"

    return sign+parity