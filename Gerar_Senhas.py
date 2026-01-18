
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


print("\033[32m\t\t\t\t\t\t=== Bem vindo ao Gerador de Senhas ===")
print("\033[32m\t\t\t\tVamos definir sua senha através da sua respostas siga os passos")
frase_geradora = str(input("\t\t\t\tDigite uma frase marcante pessoal ou de filmes,series ou novelas: "))


def gerar_senha(tamanho):
    caracteres = string.ascii_letters + string.digits + string.punctuation + frase_geradora
    senha = "".join(random.choice(caracteres) for i in range(tamanho))
    return senha


tamanho = int(input("\t\t\t\t\t\033[32m\tDigite o tamanho da senha: "))
print(gerar_senha(tamanho))
