#importações
import os, socket 


#declaração de variáveis

SOCKET_PATH = "/tmp/meias.sock"


#limpa o arquivo .sock 
if os.path.exists(SOCKET_PATH):
    os.remove(SOCKET_PATH)


#servidor com tipo de socket(unix) e tipo de conexão(sock_stream)
servidor = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
#conecta o servidor ao arquivo
servidor.bind(SOCKET_PATH)
#começa a escuta com fila de 1
servidor.listen(1)
mensagem = ""



#programa principal

os.system("clear")
print("Iniciando servidor!")

while True:
    #pega o cliente que se conectou
    conn, addr = servidor.accept()
    while True:
        
        #recebe do cliente
        data = conn.recv(56)
        #escreve o que recebeu
        print(data.decode(),end="", flush=True)
        #atribui a uma variável para testar se o servidor deve fechar
        mensagem += data.decode()
        
        #se a mensagem enviada chegou ao fim
        if not data:  
            break          
        #confirma para o cliente que recebeu 
        conn.sendall(b"recebido")   
    #print vazio para resetar o montador de mensagem
    print("")
    
    #checa se é a mensagem de desligar o servidor, se sim desliga o servidor e apaga o arquivo
    if mensagem=="fechar conexão":
        conn.close()
        servidor.close()
        os.remove(SOCKET_PATH)
        break
    #limpa a mensagem para poder verificar de novo
    mensagem = ""
    

