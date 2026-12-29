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

        if askQuestion == 1:
            FindEmail(emaildict)
        elif askQuestion == 2:
            AddNewEmail(emaildict)
        elif askQuestion == 3:
            ChangeEmail(emaildict)
        elif askQuestion == 4:
            DeleteEmail(emaildict)
        else:
            QuitAndSave(emaildict)
            break
            

def FindEmail(email):
    print("")
    print("Чей Email вы хотите узнать?")
    askEmail = input()
    print(email[askEmail])
    print("")

def AddNewEmail(email):
    print("")
    print("Введите имя:")
    key = input()
    print("Введите почту:")
    name = input()
    email[key] = name
    print("")

def ChangeEmail(email):
    print("")
    print("Введите имя, чью почту вы хотите поменять:")
    key = input()
    if key in email:
        print("Введите новую почту:")
        name = input()
        email[key] = name
    else:
        print("Ошибка, попрубуйте заново")
        ChangeEmail(email)
    print("")
    
def DeleteEmail(email):
    print("")
    print("Введите имя:")
    key = input()
    del email[key]
    print("")

def QuitAndSave(email):
    with open(tabletemail, "wb") as out:
        pickle.dump(email, out)

start()
