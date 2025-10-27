from Biblioteca import Book

libros = []

salir = False
while not salir:
    opcion = input(f"1. Agregar libro\n2. Listar libros\n3. Salir\n>> ")
    try:
        if opcion == "1":
            titulo = input("Ingrese su título: ")
            author = input("Ingrese su autor: ")
            price_input = float(input("Ingrese el precio: "))
            price = float(price_input)
            libro = Book(titulo, author, price)
            print(libro.tieneDescuento)
            libros.append(libro)
            print("Libro agregado correctamente.\n")

        elif opcion == "2":

            if libros:
                print("\nLista de libros ingresados:")
                for libro in libros:
                    print(libro)
            else:
                print("No hay libros ingresados\n")

        if opcion == "3":
            salir = False
    except ValueError as e:
        print(f"Error: {e}\nIntenta de nuevo.\n")

