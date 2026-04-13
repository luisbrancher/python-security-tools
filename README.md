# Python Security Tools

Ferramentas de segurança desenvolvidas durante a pós-graduação de Cibersegurança da PUC-PR, explorando conceitos de ethical hacking, análise de senhas e verificação de arquivos maliciosos.

> ⚠️ **Aviso:** Estas ferramentas foram desenvolvidas para fins educacionais. A utilização em sistemas sem autorização explícita do proprietário é ilegal. Use apenas em ambientes controlados e com permissão.

---

## Ferramentas

### 🔐 SSH Brute Force — `SSH-brute-force/`
Script de força bruta SSH para testes de penetração em ambientes controlados. Tenta combinações de usuário e senha contra um alvo informado pelo usuário.

**Funcionalidades:**
- Aceita listas customizadas de usuários e senhas via argumentos `--users` e `--passwords`
- Fallback para lista padrão caso nenhum argumento seja passado
- Trata múltiplos tipos de exceção (autenticação, SSH, bloqueio do servidor)
- Intervalo de 2 segundos entre tentativas para evitar bloqueio imediato

**Dependências:**
```
paramiko
```

**Como usar:**
```bash
pip install paramiko
python brute_force_SSH.py
python brute_force_SSH.py --users usuarios.txt --passwords senhas.txt
```

---

### 🔑 Pwned Validator — `pwned-validator/`
Validador de senhas com duas versões: CLI e GUI. Avalia a força da senha e consulta a API do [Have I Been Pwned (HIBP)](https://haveibeenpwned.com/) para verificar se já foi exposta em vazamentos.

A consulta à API utiliza o modelo **k-Anonymity** — apenas os 5 primeiros caracteres do hash SHA-1 da senha são enviados, garantindo que a senha nunca trafega pela rede.

**Funcionalidades:**
- Validação de força: tamanho mínimo, letras maiúsculas/minúsculas, números e caracteres especiais
- Consulta à API do HIBP via hash SHA-1 parcial
- Versão CLI (`password-pwned-validator.py`) e versão com interface gráfica em tkinter (`password-pwned-validator-GUI.py`)

**Dependências:**
```
requests
tkinter (nativo no Python 3)
```

**Como usar:**
```bash
pip install requests

# Versão CLI
python password-pwned-validator.py

# Versão GUI
python password-pwned-validator-GUI.py
```

---

### 🦠 File Checker — `file-checker/`
Verificador de arquivos que calcula o hash SHA-256 do arquivo informado e consulta a API do [VirusTotal](https://www.virustotal.com/) para verificar se já foi identificado como malicioso por algum mecanismo antivírus.

**Funcionalidades:**
- Cálculo de hash SHA-256 do arquivo
- Consulta à API v3 do VirusTotal
- Exibe quais engines detectaram o arquivo como malicioso e o total de detecções

**Dependências:**
```
requests
```

**Configuração:**
A API key do VirusTotal deve ser definida como variável de ambiente. Crie uma conta gratuita em [virustotal.com](https://www.virustotal.com/) para obter sua chave.

```bash
export VIRUSTOTAL_API_KEY="sua_chave_aqui"
```

Consulte o arquivo `.env.example` dentro da pasta `file-checker/` para referência.

**Como usar:**
```bash
pip install requests
python file_checker.py
```

---

## Tecnologias

- Python 3
- [Paramiko](https://www.paramiko.org/) — SSH client
- [Requests](https://requests.readthedocs.io/) — HTTP requests
- [Tkinter](https://docs.python.org/3/library/tkinter.html) — GUI
- [Have I Been Pwned API](https://haveibeenpwned.com/API/v3)
- [VirusTotal API v3](https://developers.virustotal.com/reference)

---

## Sobre

Ferramentas desenvolvidas como parte da pós-graduação de Cibersegurança da PUC-PR, aplicando conceitos de segurança da informação com Python.