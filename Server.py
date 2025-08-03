import socket
import sqlite3

conn = sqlite3.connect('logins.db')
cursor = conn.cursor()

def check(login, password):
    cursor.execute('''SELECT login, password FROM users WHERE login = ?''', (login,))
    try:
        user, pass_ = cursor.fetchone()
    except:
        return
    if user == login and pass_ == password:
        sock.sendto('correct',addres)
    else:
        sock.sendto('incorrect',addres)
        
sock = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
sock.bind (('192.168.24.143',2020))
client = [] 
print ('Start Server')
while 1 :
    try:
        data , addres = sock.recvfrom(1024)
        command = data.decode('utf-8').split('#')
        if command[0] == 0:
            login, password = command.split()
            check(login, password)
        print (data.decode('utf-8'))
        sock.sendto(data,addres)
        if  addres not in client : 
                client.append(addres)
        for clients in client :
                if clients == addres: 
                    continue
                sock.sendto(data,clients)
    except:
        continue

