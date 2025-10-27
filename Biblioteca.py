import random
"""import secrets"""

class Book:
    def __init__(self, title, author, price):
        if not title:
            raise ValueError("El título no puede estar vacío")
        if title.isnumeric():
            raise ValueError("El título no puede ser un número")
        if len(title) < 5:
            raise ValueError("El título no puede tener menos de 5 caracteres")
        self.__title = title

        if not author:
            raise ValueError("El autor no puede estar vacío")
        if author.isnumeric():
            raise ValueError("El autor no puede ser un número")
        self.__author = author

        if price < 0:
            raise ValueError("El precio debe ser positivo")
        self.__price = price

        self.__isbn = random.randint(10**24, 10**25-1)

    """ Esto (secrets) crea entre caracteres y números un código.
    def crearISBN(self):
        return secrets.token_hex(16)
    """
    @property
    def tieneDescuento(self):
        if self.__price > 25:
            self.__price -= 10
            return True
        else:
            return False

    def __str__(self):
        return f"ISBN: {self.__isbn}, '{self.__title}' de {self.__author} -> {self.__price:.2f}€"
