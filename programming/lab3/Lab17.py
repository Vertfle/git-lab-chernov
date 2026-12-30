



def thing_17_1(text, mod = 1000):
    """
    text - строка
    mod - остаток от деления, по умолчанию 1000

    ord() - выдаёт номер символа в кодировке
    """

    numberhash = 0
    for i in text:
        numberhash += ord(i)
    return numberhash % mod
# print(thing_17_1("fbdfdwsdsafadasfasdfasdfsadfsasdfasfasfasf"))
