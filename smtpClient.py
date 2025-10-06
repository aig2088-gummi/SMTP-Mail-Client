from socket import *

def smtp_client(port=1025, mailserver='127.0.0.1'):
    msg = "\r\n My message"
    endmsg = "\r\n.\r\n"

    # Create socket and connect
    clientSocket = socket(AF_INET, SOCK_STREAM)
    clientSocket.connect((mailserver, port))

    # Receive server greeting
    recv = clientSocket.recv(1024).decode()
    print(recv)

    # HELO command
    heloCommand = "HELO Alice\r\n"
    clientSocket.send(heloCommand.encode())
    recv1 = clientSocket.recv(1024).decode()
    print(recv1)

    # MAIL FROM
    mailFrom = "MAIL FROM:<alice@example.com>\r\n"
    clientSocket.send(mailFrom.encode())
    recv2 = clientSocket.recv(1024).decode()
    print(recv2)

    # RCPT TO
    rcptTo = "RCPT TO:<bob@example.com>\r\n"
    clientSocket.send(rcptTo.encode())
    recv3 = clientSocket.recv(1024).decode()
    print(recv3)

    # DATA
    dataCmd = "DATA\r\n"
    clientSocket.send(dataCmd.encode())
    recv4 = clientSocket.recv(1024).decode()
    print(recv4)

    # Send message
    clientSocket.send(msg.encode())
    clientSocket.send(endmsg.encode())
    recv5 = clientSocket.recv(1024).decode()
    print(recv5)

    # QUIT
    quitCmd = "QUIT\r\n"
    clientSocket.send(quitCmd.encode())
    recv6 = clientSocket.recv(1024).decode()
    print(recv6)

    # Close connection
    clientSocket.close()

if __name__ == '__main__':
    smtp_client(1025, '127.0.0.1')
