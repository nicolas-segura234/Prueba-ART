import random

# Funcion que genera un numero entero aleatorio del 1 al 5
def num_aleatorio_5():
    return random.randint(1, 5)

# Funcion que genera un numero entero aleatorio del 1 al 7
# a partir de la funcion previa. El resultado de usar dos veces
# la funcion anterior lleva a un numero aleatorio entre 1 y
# 25. Por ello, se cogen los valores unicamente por debajo o iguales
# a 21, que si son multiplos de 7. Una vez hecho el recorte, se calcula
# el resto de [0, 20] con 7, que da un numero entre [0, 6] y se le 
# suma 1, obteniendo un numero aleatorio del 1 al 7.

def num_aleatorio_7():
    while True:
        y = (num_aleatorio_5() - 1) * 5 + num_aleatorio_5()
        if y <=21:
            return (y - 1) % 7 +1
        
# Para la verificacion se itera el codigo 100 veces y se muestra por
# pantalla cuantas veces se obtiene cada numero. Al no ser tantas iteraciones
# aparece una variacion normal pero que es esperada.

prueba = {}
for i in range (1,8):
    prueba[i] = 0

for _ in range (100):
    prueba[num_aleatorio_7()] += 1

print("Número de veces que ha salido cada numero del 1 al 7 en 100 iteraciones")
for num in prueba:
    print(f" {num}: {prueba[num]}")
