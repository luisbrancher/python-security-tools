# 1 Usuário digita uma senha. 2 O programa avalia força (tamanho, maiúsculas, etc). 3 Consulta a API do Have I Been Pwned (HIBP). 4 Mostra se a senha foi vazada.
import string
import hashlib
import requests

def forca_senha(senha):
    minusculas = string.ascii_lowercase  # 'abcdefghijklmnopqrstuvwxyz'
    maiusculas = string.ascii_uppercase  # 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    numeros = string.digits              # '0123456789'
    especiais = string.punctuation       # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
    regra_maiuscula = False
    regra_minuscula = False
    regra_numero = False
    regra_especial = False
    
    for char in senha:
        if char in maiusculas:
            regra_maiuscula = True
        elif char in minusculas:
            regra_minuscula = True
        elif char in numeros:
            regra_numero = True
        elif char in especiais:
            regra_especial = True
    
    if regra_maiuscula == True and regra_minuscula == True and regra_numero == True and regra_especial == True and len(senha) >= 8:
        print("A senha é forte.\n")
    else:
        print("A senha não é forte.\n")

    if regra_maiuscula == False:
        print("A senha deve ter pelo menos uma letra maiúscula")

    if regra_minuscula == False:
        print("A senha deve ter pelo menos uma letra minúscula")
        
    if regra_numero == False:
        print("A senha deve ter pelo menos um número")

    if regra_especial == False:
        print(f"A senha deve ter pelo menos um caractere especial: {especiais}")

    if len(senha) < 8:
        print(f"A senha deve ter pelo menos oito caracteres")

def vazou(senha):
    vazada = False
    hash_sha1 = hashlib.sha1(senha.encode('utf-8')).hexdigest().upper()

    prefixo = hash_sha1[:5]
    sufixo = hash_sha1[5:]
    url = f"https://api.pwnedpasswords.com/range/{prefixo}" # API request

    # solicita a resposta para o link e trata erro com exept
    try:
        resposta = requests.get(url)
        resposta.raise_for_status()
    except requests.RequestException as e:
        print(f"Erro na requisição: {e}")
        return  
 
    if resposta.status_code != 200:
        raise RuntimeError(f"Erro na API: {resposta.status_code}")

    # salva os hashs de resposta obtidos atravez do link  
    hashes = resposta.text.splitlines()

    # compara cada hash retornado para ver se bate com o usado para gerar o link    
    for linha in hashes:
        hash_retornado, qtd = linha.split(":")
        if hash_retornado == sufixo:
            print(f"\nA senha '{senha}' já foi vazada {qtd} vezes.\n")
            vazada = True
        
    if vazada == False:
        print(f"\nA senha '{senha}' nunca vazou.\n")


print("""
++++++++++++++++++++++++++++++++++++++++++++
-----  Insira a senha desejada para  -------
----  testar a força e verificar no  -------
-------  Have I Been Pwned (HIBP)  ---------
--------  se já vazou alguma vez  ----------
++++++++++++++++++++++++++++++++++++++++++++
      """)

senha = input("Digite a senha: ")

forca_senha(senha)
vazou(senha)

input("Aperte enter para sair.\n")
exit()