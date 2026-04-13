# 1 Usuário escolhe um arquivo  2 O programa calcula o hash SHA-256  3 Compara esse hash numa base como o VirusTotal  4 Mostra se o arquivo já foi identificado como malicioso
import hashlib
import requests
import os

# informe a API key do VirusTotal
api_key = os.getenv("VIRUSTOTAL_API_KEY")

# calculo da hash-sha256 do arquivo com hashlib
def calculo_hash(caminho):
    with open(caminho, "rb") as arquivo:
        bytes_arquivo = arquivo.read()
        hash_sha256 = hashlib.sha256(bytes_arquivo).hexdigest()
    return hash_sha256

# check se a hash ja foi reportada como maliciosa ou não
def malicioso(hash):
    url = f"https://www.virustotal.com/api/v3/files/{hash}"
    header = {'x-apikey': api_key}
    # solicita a resposta com header da API Key para o link
    try:
        resposta = requests.get(url, headers=header)
        resposta.raise_for_status()
    except requests.RequestException as e:  # e = convencao error
        print(f"Erro na requisição: {e}")
        return
    # Converte a resposta da API (em JSON) para um dicionário Python
    dados = resposta.json()
    # Acessa a parte do JSON onde ficam os resultados das engines antivírus
    resultados = dados["data"]["attributes"]["last_analysis_results"]
    # ve se é malicioso
    maliciosos = 0
    for engine in resultados:
        if resultados[engine]["category"] == "malicious":
            maliciosos += 1
            print(f"Malicioso na {engine}")
    # output
    if maliciosos > 0:
        print(f"Arquivo malicioso detectado por {maliciosos} mecanismos.")
    else:
        print("Nenhum mecanismo detectou o arquivo como malicioso.")


path = input("Indique o local do aquivo: ")

malicioso(calculo_hash(path))