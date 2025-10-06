#imports
import socket, os

#declaração de variáveis
SOCKET_PATH = "/tmp/meias.sock"

mensagem = "2"


#prgrama principal

os.system("clear")
print("inicidanoc cliente.")

#loop que envia mensagens infinitamente (fim do loop se for enviada uma string vazia)
while mensagem:
    mensagem = input("Digite a mensagem a enviar pro servidor: ")
    
    #avisa se o servidor não criou o arquivo
    if not os.path.exists(SOCKET_PATH):
        print("Socket não encontrado:", SOCKET_PATH)
    #se o servidor criou o arquivo, cria o objeto cliente com tipo de socket e tipo de conexão    
    else:
        #cliente: unix, conexão escolhida: segura e mais lenta
        cliente = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        cliente.settimeout(3.0)
        try:
            #conecta ao servidor por meio do .sock
            cliente.connect(SOCKET_PATH)

            #divide a mensagem em uma sequencia de cacteres e evnia caracter por caracter ao servidor
            for msg in mensagem:
                cliente.sendall(msg.encode())
                resposta = cliente.recv(56) 
            #se existe resposta do servidor, imprime a resposta    
                print("Servidor:", resposta.decode('utf-8'))
       
        #trata excesões

        #se não existe resposta do servidor, informa o não recebimento   
        except socket.timeout:
            print("Nenhuma resposta recebida.")

        except Exception as e:
            print("Erro no cliente:", e)
        #fecha conexão
        finally:
            cliente.close()

