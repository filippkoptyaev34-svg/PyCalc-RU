import time
import sys
while True:
    print("нажмите 1 для сложения")
    print("нажмите 2 для вычитания")
    print("нажмите 3 для умножения")
    print("нажмите 4 для деления")
    print('нажмите 5 или другое число больше 4х если вы тупой')
    q=int(input("vvedite cifry 1-4: "))
    if q == 1:
        w=int(input("pervoe: "))
        e=int(input("vtoroje: "))
        print(w+e)
    if q == 2:
        r=int(input("pervoje: "))
        t=int(input("vtoroje: "))
        print(r-t)
    if q == 3:
        y=int(input("pervoje: "))
        u=int(input("vtoroje: "))
        print(y*u)
    if q == 4:
        i=int(input("pervoje: "))
        o=int(input("vtoroje: "))
        print(i/o)
    elif q >= 4:
        print("я промолчу")
        a=input("для выхода напишите 1: ")
        if a == '1':
            break
s=input("нажмите любую клавишу: ")
if s == 1:
    sys.exit()
