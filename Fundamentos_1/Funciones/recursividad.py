

"""Aplicamos recursividad para aprender logica de programacion """

def fibonaccci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonaccci(n-1) + fibonaccci(n -2)



for i in range(21):
    print(fibonaccci(i))