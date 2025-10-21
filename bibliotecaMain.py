from Biblioteca import Book

libros = []

salir = False
while not salir:
    titulo = input("-1 para salir.\nIngrese su título: ")
    if titulo == "-1":
        salir = True
    else:
        author = input("Ingrese su autor: ")
        price_input = input("Ingrese el precio: ")

        try:
            price = float(price_input)
            libro = Book(titulo, author, price)
            libro.tieneDescuento()
            libros.append(libro)
            print("Libro agregado correctamente.\n")
        except ValueError as e:
            print(f"Error: {e}\nIntenta de nuevo.\n")

    print("\nLista de libros ingresados:")
    for libro in libros:
        print(libro)