# 1 Usuário digita uma senha. 2 O programa avalia força (tamanho, maiúsculas, etc). 3 Consulta a API do Have I Been Pwned (HIBP). 4 Mostra se a senha foi vazada.
import string
import hashlib
import requests
import tkinter as tk
from tkinter import messagebox

def forca_senha(senha):
    minusculas = string.ascii_lowercase  # 'abcdefghijklmnopqrstuvwxyz'
    maiusculas = string.ascii_uppercase  # 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    numeros = string.digits              # '0123456789'
    especiais = string.punctuation       # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
    regra_maiuscula = False
    regra_minuscula = False
    regra_numero = False
    regra_especial = False

    mensagens = []
    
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
        mensagens.append("✅ A senha é forte.\n")
    else:
        mensagens.append("❌ A senha não é forte.\n")

    if regra_maiuscula == False:
        mensagens.append("A senha deve ter pelo menos uma letra maiúscula")

    if regra_minuscula == False:
        mensagens.append("A senha deve ter pelo menos uma letra minúscula")
        
    if regra_numero == False:
        mensagens.append("A senha deve ter pelo menos um número")

    if regra_especial == False:
        mensagens.append(f"A senha deve ter pelo menos um caractere especial: {especiais}")

    if len(senha) < 8:
        mensagens.append(f"A senha deve ter pelo menos oito caracteres")
    
    return "\n".join(mensagens)

def vazou(senha):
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

    # salva os hashs de resposta obtidos atravez do link  
    hashes = resposta.text.splitlines()

    # compara cada hash retornado para ver se bate com o usado para gerar o link    
    for linha in hashes:
        hash_retornado, qtd = linha.split(":")
        if hash_retornado == sufixo:

            return True
        
    return False

def validar():
    senha = entrada.get()
    if not senha:
        messagebox.showwarning("Aviso", "Digite uma senha.")
        return

    resultado = forca_senha(senha)

    vazada = vazou(senha)
    if vazada is True:
        resultado += "\n\n⚠️ Essa senha já foi vazada!"
    elif vazada is False:
        resultado += "\n\n✅ Essa senha nunca foi vazada."
    else:
        resultado += "\n\n⚠️ Erro ao consultar a API."

    texto_resultado.config(text=resultado)


# Interface
janela = tk.Tk()
janela.title("Validador de Senha")
janela.geometry("650x300")

# Texto de instrução
tk.Label(janela, text="Digite uma senha:").pack(pady=5)

# Campo de entrada
entrada = tk.Entry(janela, width=40)
entrada.pack(pady=5)

# Botão de validação
tk.Button(janela, text="Validar", command=validar).pack(pady=10)

# Label para mostrar resultado
texto_resultado = tk.Label(janela, text="", justify="center", wraplength=600)
texto_resultado.pack(pady=10)

# Botão de sair
tk.Button(janela, text="Sair", command=quit).place(relx=0.9, rely=0.93, anchor="s")

# Inicia a interface
janela.mainloop()