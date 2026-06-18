inf = 1.44 * 1024 * 1024
page = 100
strings = 50
num = 25
sym = 4

books = int(inf // (page * strings * num * sym))

print("Количество книг, помещающихся на дискету:", books)