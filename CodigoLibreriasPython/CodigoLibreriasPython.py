def arreglo_aves(arreglo_original):
    print("Los valores iniciales del arreglo son:\n")
    for ave in arreglo_original:
        print(ave, end=" ")
    print("\n")

def push_arreglo_aves(arreglo_original):
    arreglo_final = arreglo_original.copy()
    arreglo_final.append("Guacamayo")
    arreglo_final.append("Periquitos Australianos")
    arreglo_final.append("Cacatúa")

    print("Los valores del arreglo despues de insertar son:\n")
    for ave in arreglo_final:
        print(ave, end=" ")
    print("\n")

    return arreglo_final

def main():
    aves = ["Loro gris", "Paloma de diamantes", "Loro Verde"]

    print("Los valores de la lista antes de insertar son:")
    for ave in aves:
        print(ave, end=" ")
    print("\n")

    aves.append("Guacamayo")
    aves.append("Periquitos Australianos")
    aves.append("Cacatúa")

    print("Los valores de la lista despues de insertar son:")
    for ave in aves:
        print(ave, end=" ")
    print("\n")

    arreglo_aves(aves)
    push_arreglo_aves(aves)

if __name__ == "__main__":
    main()
