"""
Escribir una función empaquetar para una lista.

Empaquetar significa indicar la repetición de valores consecutivos mediante una tupla
 (valor, cantidad de repeticiones).
Por ejemplo, empaquetar [1, 1, 1, 3, 5, 1, 1, 3, 3]
debe devolver [(1, 3), (3, 1), (5, 1), (1, 2), (3, 2)].
"""


def empaquetar(lista):



    lista_empaquetada = []
    valor_actual = lista[0]
    contador = 1

    # Recorremos desde el segundo elemento para comparar con el anterior
    for i in range(1, len(lista)):
        if lista[i] == valor_actual:
            contador += 1
        else:
            lista_empaquetada.append((valor_actual, contador))
            valor_actual = lista[i]
            contador = 1

    # Añadir el último valor y su contador
    lista_empaquetada.append((valor_actual, contador))

    return lista_empaquetada

# --- Ejemplos de uso ---

if __name__ == "__main__":
    lista_ejemplo = [1, 1, 1, 3, 5, 1, 1, 3, 3]
    resultado = empaquetar(lista_ejemplo)

    print(f"Lista original: {lista_ejemplo}")
    print(f"Lista empaquetada: {resultado}")

    # Ejemplo de una lista sin repeticiones consecutivas
    lista_simple = [1, 2, 3, 4]
    print(f"\nLista original: {lista_simple}")
    print(f"Lista empaquetada: {empaquetar(lista_simple)}")

    # Ejemplo con repeticiones al final
    lista_final = [4, 4, 2, 2, 2]
    print(f"\nLista original: {lista_final}")
    print(f"Lista empaquetada: {empaquetar(lista_final)}")




