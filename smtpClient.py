from socket import *

def smtp_client(port=1025, mailserver='127.0.0.1'):
    msg = "\r\nHello!"
    endmsg = "\r\n.\r\n"

    # Create TCP socket
    clientSocket = socket(AF_INET, SOCK_STREAM)
    clientSocket.connect((mailserver, port))

    # Read greeting from server
    recv = clientSocket.recv(1024).decode()
    #print("Server:", recv)
    #if recv[:3] != '220':
     #   print("Error: 220 reply not received from server.")

    # Send HELO command
    clientSocket.sendall(b'HELO Alice\r\n')
    recv1 = clientSocket.recv(1024).decode()
   # print("Server:", recv1)

    # Send MAIL FROM command
    clientSocket.sendall(b'MAIL FROM:<alice@localhost>\r\n')
    recv2 = clientSocket.recv(1024).decode()
   #print("Server:", recv2)

    # Send RCPT TO command
    clientSocket.sendall(b'RCPT TO:<bob@localhost>\r\n')
    recv3 = clientSocket.recv(1024).decode()
   #print("Server:", recv3)

    # Send DATA command
    clientSocket.sendall(b'DATA\r\n')
    recv4 = clientSocket.recv(1024).decode()
    #print("Server:", recv4)

    # Send message data
    clientSocket.sendall(msg.encode())
    clientSocket.sendall(endmsg.encode())
    recv5 = clientSocket.recv(1024).decode()
    #print("Server:", recv5)

    # Send QUIT command
    clientSocket.sendall(b'QUIT\r\n')
    recv6 = clientSocket.recv(1024).decode()
    #print("Server:", recv6)

    clientSocket.close()

if __name__ == '__main__':
    smtp_client()

