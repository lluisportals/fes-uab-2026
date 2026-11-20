###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.
def saludar_a(nom, salutació ="Hola"):
    print(f"{salutació}, {nom}!")

saludar_a("Lluís")
saludar_a("Jotavait")
saludar_a("The Thón")


# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.
def es_parell(numero):
    if numero % 2 == 0:
        return True
    else:
        return False

print(es_parell(2))
print(es_parell(3))

# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.
def es_parell(numeros):
    suma = 0
    for num in numeros:
        suma += num
    return suma / len(numeros)

print(es_parell({9,2,3,4,8}))


# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.
def sumar_tot(*args):
    suma = 0
    for num in args:
        suma = suma + num
    return suma

print(sumar_tot(1,2,3,4,5))

# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().
def taula_multiplicar(numero, limit=10):
    for i in range(1, limit + 1):
        print(f"{numero} x {i} = {numero * i}")

taula_multiplicar(3, 100)
    

# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).
def mostrar_perfil(**kwargs):
    for clau, valor in kwargs.items():
        print(f"{clau}: {valor}")

mostrar_perfil(nom="Lluís", edat=19, grau="Telecos")

# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.
def factorial_funct(n):
    resultat = 1
    num = 1
    while num <= n:
        resultat = resultat * num
        num += 1
    return resultat

def maxim(numeros):
    max = numeros[0]
    for numero in numeros:
        if numero > max:
            max = numero
    return max

print(f"El factorial de 4 és {factorial_funct(4)}")
print(f"El máxim és {maxim([12, 45, 67, 89, 1200])}")

# Exercici 8: Comptar vocals
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.
def comptar_vocals(text):
    vocals = "aeiouàèéíòóúïü"
    n = 0
    for lletra in text.lower():
        if lletra in vocals:
            n += 1
    return n


print(f"Vocals a 'Hola Món': {comptar_vocals('Hola Món')}")  
print(f"Vocals a 'Enginyeria': {comptar_vocals('Enginyeria')}")  


# Exercici 9: Retorn múltiple (mínim i màxim)
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.
def minim_i_maxim(numeros):
    minim = numeros[0]
    maxim = numeros[0]
    for numero in numeros[1:]:
        if numero < minim:
            minim = numero
        if numero > maxim:
            maxim = numero
        return maxim, minim
    min, max = minim_i_maxim([5, 6, 12, 3, 13, 20, 24])
    print(f"El valor mínim és {min} i el valor máxim és {max}")

# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.
def es_palindrom(nom):
    text = nom.lower()
    return text == text[::-1]

print(es_palindrom("Anna"))
print(es_palindrom("Kayak"))
print(es_palindrom("Balatro"))