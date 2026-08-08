#Los n numeros positivos de manera descendente a travez de una recursividad 
def codigo(n):
    if n == 1:
        return 1
    else:
        print(n)
        return codigo(n-1)
    
print(codigo(20))
    
    
