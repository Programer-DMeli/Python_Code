#Programa que invierte un texto
def revers_text(text):
    if len(text) <= 1:
        return text
    return text[-1] + revers_text(text[:-1])

text = input("Ingresa un valor strings: ")
print(revers_text(text))




