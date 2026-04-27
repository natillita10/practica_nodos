import LinkedList

lista = LinkedList.CircularLinkedList()

while True:
    print("Menú")
    print("1- Insertar al final")
    print("2 - Mostrar lista")
    print("3 - Josephus")
    print("4 - Salir")

    opcion = input("Elige una opcion: ")

    match opcion:
        case "1":
            data = input("Ingrese el dato: ")
            lista.insert_at_end(data)
        case "2":
            lista.display()
        case "3":
            k = int(input("Ingrese el numero: "))
            print(lista.Josephus(k))
        case "4":
            print ("Ha salido del programa")
            break
        case _:
            print ("Opcion invalida, Ingrese un numero valido")