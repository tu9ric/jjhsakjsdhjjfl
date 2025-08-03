import tkinter as tk
from tkinter import *
import time
import socket
import datetime

class Main(tk.Frame):
    def __init__(self, root):
        super().__init__(root)
        self.con = True
        self.font=("Times", 12)
        self.root = root
        self.root.title('Наш маленький чатик')
        self.root.geometry('700x400')
        self.root.resizable(False,False)
        self.pack()
        self.var = StringVar()
        self.init_main()
        
    def init_main(self):
        tk.Label(self, text = 'Имя', font = self.font).grid(pady = 10, padx=10,row = 0, column = 0,sticky = 'we')

        self.entry_name = tk.Entry(self,font = self.font)
        self.entry_name.grid(pady = 10, ipadx=10, padx=10,row = 0, column = 1,sticky = 'we')

        self.button_con = tk.Button(self, width = 10, text = 'Connect',relief = 'flat', font = self.font, command = lambda : self.connect(self.entry_name.get(), self.root, self.var))
        self.button_con.grid(row = 0, column = 2, pady = 10, padx=10)
        
        
        self.label = tk.LabelFrame(self, text = 'Контакты')    
        self.label.grid(row = 1, column = 0, sticky='wesn',padx = 5, pady=5)
      
        self.label2 = tk.LabelFrame(self, text = 'Чаткецкий')
        self.label2.grid(row = 1, column = 1,columnspan=2,sticky='wesn',padx = 5,pady=5)

        self.text = tk.Text(self.label2)
        self.text.pack(pady = 5, padx =5, fill = 'both')

        self.button = tk.Button(self, width = 10, font = self.font,text = 'Send',relief = 'flat', command = lambda : self.send_mes(self.entry_name.get(),self.entry_mes.get()))
        self.button.grid(pady = 10, padx=10,row = 2, column = 2)
        
        self.entry_mes= tk.Entry(self, font = self.font,textvariable = self.var)
        self.entry_mes.grid(pady = 10,padx=10,sticky = 'we', columnspan=2,row=2,column=0)
        
        self.columnconfigure(0, weight = 5)
        self.columnconfigure(1, weight = 30)

        self.rowconfigure(1, weight =30)

        self.entry_mes.bind('<Return>', lambda event: self.send_mes_ent(event, self.entry_name.get(),self.entry_mes.get()))

        for i in range(9):
            button=Button(self.label, width=10,font=self.font,text=str(i)).pack(side='top',padx = 5)
            #button.bind('<Button-1>',lambda event,x = button:print_(x))
        
    def connect(self, name, root, text):
        if self.con and name!='':
            self.client = Client(name, self.root, self.text)
            self.root.after(10,self.message_get)
            self.entry_mes.focus_set()
            self.con = False
            self.button_con['text'] = 'Disconnect'
        else:
            self.client.disconnect(name)
            self.button_con['text'] = 'Connect'
            self.con = True

    def send_mes(self, name, text):
        self.client.message_send(name,text)
        self.entry_mes.delete(0, 'end')

    def send_mes_ent(self, event, name, text):
        self.client.message_send(name,text)
        self.entry_mes.delete(0, 'end')

    def message_get(self):
        self.client.message_get()
        
    def text_insert(self, pos, text):
        self.text.insert(pos, text)

class Client(Main):
    def __init__(self, name, root, text):
        self.server = '192.168.24.143', 2020  # Данные сервера
        self.root = root
        self.name = name # Вводим наш псевдоним
        self.socket = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
        self.socket.bind(('', 0)) # Задаем сокет как клиент
        self.socket.sendto(('['+datetime.datetime.today().strftime("%d.%m.%Y-%H.%M.%S")+'] '+self.name+' Connect to server').encode('utf-8'), self.server)# Уведомляем сервер о подключении

    def disconnect(self, name):
        self.socket.sendto(('['+datetime.datetime.today().strftime("%d.%m.%Y-%H.%M.%S")+'] '+name+': '+'вышел из чата').encode('utf-8'), self.server)
        self.socket.close()
        
    def message_send(self, name, text):
        self.socket.sendto(('['+datetime.datetime.today().strftime("%d.%m.%Y-%H.%M.%S")+'] '+name+': '+text).encode('utf-8'), self.server)

    def message_get(self):
        try:
            self.socket.setblocking(False)
            try:
                data = self.socket.recv(1024)
                app.text_insert('end', data.decode('utf-8')+'\n')
            except:
                self.root.after(10,self.message_get)
                return
            self.root.after(10,self.message_get)
            return
        except:
            return
        
if __name__ == "__main__":
    root = Tk()
    app = Main(root)

    
