import random
import string
print("\033[32m")
print("""
 ██████╗ ███████╗██████╗  █████╗ ██████╗  ██████╗ ██████╗ 
██╔════╝ ██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔═══██╗██╔══██╗
██║  ███╗█████╗  ██████╔╝███████║██║  ██║██║   ██║██████╔╝
██║   ██║██╔══╝  ██╔══██╗██╔══██║██║  ██║██║   ██║██╔══██╗
╚██████╔╝███████╗██║  ██║██║  ██║██████╔╝╚██████╔╝██║  ██║
 ╚═════╝ ╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝  ╚═════╝ ╚═╝  ╚═╝

██████╗ ███████╗    ███████╗███████╗███╗   ██╗██╗  ██╗ █████╗ 
██╔══██╗██╔════╝    ██╔════╝██╔════╝████╗  ██║██║  ██║██╔══██╗
██║  ██║█████╗      ███████╗█████╗  ██╔██╗ ██║███████║███████║
██║  ██║██╔══╝      ╚════██║██╔══╝  ██║╚██╗██║██╔══██║██╔══██║
██████╔╝███████╗    ███████║███████╗██║ ╚████║██║  ██║██║  ██║
╚═════╝ ╚══════╝    ╚══════╝╚══════╝╚═╝  ╚═══╝╚═╝  ╚═╝╚═╝  ╚═╝
""")
print("\033[0m")
largura = 80

print("Bem vindo ao gerador de senhas")
print("Vamos definir sua senha através da sua respostas siga os passos")
frase_geradora = str(input("Digite uma frase marcante pessoal ou de filmes,series ou novelas: "))


def gerar_senha(tamanho):
    caracteres = string.ascii_letters + string.digits + string.punctuation + frase_geradora
    senha = "".join(random.choice(caracteres) for i in range(tamanho))
    return senha


tamanho = int(input("Digite o tamanho da senha: "))
print(gerar_senha(tamanho)
