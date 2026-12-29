import pickle


tabletemail = "electronicsmail.data"


# with open(tabletwithemails, "rb") as input:
#   emaildict = pickle.load(input)
# testtttt = {"A": "A@gmail.com",
#             "B": "B@gmail.com"
#             }
# with open("electronicsmail.data", "wb") as put:
#     pickle.dump(testtttt, put)



def start():
    with open(tabletemail, "rb") as put:
        emaildict = pickle.load(put)

    while True:
        print("Выберите, что хотите сделать:\n" \
        "1 - Отыскать адрес электронной почты человека\n" \
        "2 - Добавить новое имя и адрес электронной почты\n" \
        "3 - Изменить существующий адрес электронной почты\n" \
        "4 - Удалить существующее имя и адрес электронной почты\n" \
        "5 - Выйти из программы")
        print(f"({emaildict})")
        askQuestion = int(input())

            

start()
