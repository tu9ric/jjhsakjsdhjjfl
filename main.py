from tkinter import *
from socket import *
import sqlite3

font = 'sans-serif'
symbol = [chr(i) for i in range(65, 91)]

host = '192.168.24.143' 
port = 2020
server = (host, port)
tcp_socket = socket(AF_INET, SOCK_DGRAM)
tcp_socket.bind(('', 0))


#функция для создания окна приложения
def chat():
    root.withdraw()
    top = Toplevel()
    top.geometry('800x600')
    top.title('It\'s not telega!')
    frame_text = Frame(top)
    frame_text.pack(fill = X, padx = 5, ipady = 5)

    text = Text(frame_text, font = font)
    text.pack(side = LEFT, fill = X)
    frame_message = Frame(top)
    frame_message.pack()
    entry_m = Entry(frame_message, width = 60, font = font)
    entry_m.pack(side = LEFT)
    Button(frame_message, text = 'Отправить', command = lambda : send(entry_m.get())).pack(side = LEFT, padx = 5, ipady = 5 )

    scroll = Scrollbar(frame_text, command=text.yview) 
    scroll.pack(side=LEFT, fill=Y, padx = 5, ipady = 5 ) 
    text.config(yscrollcommand=scroll.set) 


def check(login, password):
    tcp_socket.sendto((f'0#{login} {password}').encode('utf-8'), server)
    try:
        self.socket.setblocking(False)
        try:
            data = self.socket.recv(1024)
            data = data.decode('utf-8')
            print(data)
        except:
            return
    except:
        return
    if data == 'correct':
        chat()
    

#ФУНКЦИЯ ДЛЯ ПРОВЕРКИ ВВОДА ПАРОЛЯ И ЛОГИНА
def correct_(a, b):
    error_l = False
    if len(a) not in range(8, 17):
        print('Имя пользователя должно быть от 8 до 16 символов')
    else:
        for i in range(len(a)):
            if a[i].upper() not in symbol and a[i] not in [str(j) for j in range(1,10)] and i != 0 :
                print('Имя пользователя содержит некорректные символы')
            elif i == 0 and a[i].upper() not in symbol:
                print('Имя пользователя содержит некорректные символы')
                error_l = True
                break
    if not error_l:
        if len(b) not in range(6, 32):
            print('Пароль не должен быть короче 6 и не длиннее 32 символов. ')
        else:
            for j in range (len(b)):
                if b[j].upper() not in symbol + [str(k) for k in (1,10)]+list('#@!$%*'):
                    print('Пароль содержит некорректные символы')
                    break
            chat()



#Создание окна авторизации
root = Tk()
root.title('Авторизация')
root.geometry('400x250')
root.resizable(False, False)

    #поле логин
Label(root, text = 'ЛОГИН', font = font).pack(pady = 10)
entry_l = Entry(root, width = 35, font = font, justify = CENTER)
entry_l.pack(pady = 10)



    #поле пароль
Label(root, text = 'ПАРОЛЬ', font = font).pack()
entry_p = Entry(root, width = 35, font = font, justify = CENTER, show = '*')
entry_p.pack(pady = 10)


    #Кнопка
Button(root, text = 'Войти', font = font, relief = GROOVE,
       command = lambda : check(entry_l.get(), entry_p.get())).pack(ipadx = 10)
Button(root, text = 'Регистрация', font = font, relief = FLAT).pack(ipadx = 10)

root.mainloop()



