# 🔧 Guia de Configuração - WhatsApp Woaba Agent

## 📋 Pré-requisitos

### 1. Instalar Python

Você precisa ter Python 3.8 ou superior instalado.

**Instalação no Windows:**

1. Baixe Python de: https://www.python.org/downloads/
2. Durante a instalação, **marque a opção "Add Python to PATH"**
3. Após a instalação, reinicie o terminal

**Verificar instalação:**
```bash
python --version
```

### 2. Instalar Git (Opcional mas recomendado)
Baixe de: https://git-scm.com/downloads

---

## 🚀 Instalação do Projeto

### Passo 1: Abrir o Terminal no Diretório do Projeto

```powershell
cd C:\Users\johnb\whatsapp-woaba-agent
```

### Passo 2: Criar Ambiente Virtual (Recomendado)

```bash
python -m venv venv
```

**Ativar o ambiente virtual:**

**PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Se der erro de política de execução:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**CMD:**
```bash
venv\Scripts\activate
```

### Passo 3: Instalar Dependências

```bash
pip install -r requirements.txt
```

---

## 🔑 Configuração das Credenciais

### Passo 1: Copiar o arquivo .env.example

```bash
copy .env.example .env
```

Ou renomeie manualmente o arquivo `.env.example` para `.env`

### Passo 2: Editar o arquivo .env

Abra o arquivo `.env` e preencha com suas credenciais:

```env
# WhatsApp Business API
WHATSAPP_API_URL=https://graph.facebook.com/v18.0
WHATSAPP_ACCESS_TOKEN=COLE_SEU_TOKEN_AQUI
WHATSAPP_PHONE_NUMBER_ID=COLE_SEU_ID_AQUI
WHATSAPP_VERIFY_TOKEN=crie_um_token_secreto_aqui

# Wooba API
WOABA_BASE_URL=https://api.wooba.com.br
WOABA_API_KEY=sua_chave_api_wooba
WOABA_API_SECRET=seu_secret_wooba

# Flask
FLASK_APP=app.py
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5000
```

---

## 📱 Obter Credenciais do WhatsApp Business

### 1. Criar Conta no Meta for Developers

1. Acesse: https://developers.facebook.com/
2. Faça login com sua conta Facebook
3. Clique em "Meus Apps" > "Criar App"
4. Selecione "Business" como tipo de app
5. Preencha as informações solicitadas

### 2. Adicionar WhatsApp ao App

1. No dashboard do app, vá em "Adicionar Produto"
2. Selecione "WhatsApp" > "Configurar"
3. Complete a configuração básica

### 3. Obter Access Token

1. Vá em WhatsApp > Configuration
2. Em "Temporary access token", clique em "Copy" ou "Add or manage"
3. Cole no arquivo `.env` como `WHATSAPP_ACCESS_TOKEN`

### 4. Obter Phone Number ID

1. Em WhatsApp > Configuration
2. Em "From", você verá um número de telefone e um ID
3. Cole o ID no arquivo `.env` como `WHATSAPP_PHONE_NUMBER_ID`

### 5. Criar Verify Token

1. Crie um token qualquer (ex: "meu_token_secreto_123")
2. Anote esse token
3. Cole no arquivo `.env` como `WHATSAPP_VERIFY_TOKEN`
4. Você precisará usar esse mesmo token ao configurar o webhook

---

## 🌐 Obter Credenciais da API Wooba

1. Acesse: https://www.wooba.com.br/developer
2. Faça login ou crie uma conta
3. Acesse a área de desenvolvedor
4. Crie um novo app/projeto
5. Copie a `API Key` e `API Secret`
6. Cole no arquivo `.env`

---

## 🧪 Testar Localmente

### Opção 1: Testar sem Webhook (Envio manual)

1. Inicie o servidor:
```bash
python app.py
```

2. Teste enviando uma mensagem via API:
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/send-test" -Method POST -Body '{"to":"5511999999999","message":"Teste"}' -ContentType "application/json"
```

### Opção 2: Testar com Webhook (Usando ngrok)

1. **Instalar ngrok:**

Baixe de: https://ngrok.com/download

Ou via chocolatey (se instalado):
```bash
choco install ngrok
```

2. **Iniciar o servidor Flask:**
```bash
python app.py
```

3. **Em outro terminal, iniciar ngrok:**
```bash
ngrok http 5000
```

4. **Configurar o webhook no WhatsApp:**

- Copie a URL HTTPS do ngrok (ex: `https://abc123.ngrok.io`)
- Vá em Meta for Developers > WhatsApp > Configuration > Webhook
- Clique em "Configurar webhook"
- URL: `https://sua-url-ngrok.com/webhook`
- Verify Token: use o mesmo do arquivo `.env`
- Eventos a assinar:
  - ✅ messages
  - ✅ message_deliveries
  - ✅ message_reads

5. **Enviar uma mensagem para o número configurado**

---

## 🚀 Executar o Servidor

### Modo Desenvolvimento

```bash
python app.py
```

O servidor iniciará em: `http://localhost:5000`

### Verificar Saúde do Servidor

Abra no navegador: `http://localhost:5000/health`

---

## 📝 Próximos Passos

1. ✅ Configure as credenciais no `.env`
2. ✅ Instale as dependências
3. ✅ Teste o servidor localmente
4. ✅ Configure o webhook do WhatsApp
5. ✅ Faça deploy em um servidor (Heroku, Railway, etc.)

---

## 🆘 Problemas Comuns

### Python não encontrado

**Solução:** Adicione Python ao PATH do sistema ou use a instaladora completa.

### Erro ao instalar dependências

**Solução:** Use:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Erro de política de execução (PowerShell)

**Solução:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Webhook não recebe mensagens

**Soluções:**
- Verifique se o servidor está rodando
- Verifique se o ngrok está ativo
- Verifique se o URL do webhook está correto
- Verifique os eventos assinados no painel do Meta

---

## 📞 Suporte

Para mais informações, consulte:
- README.md (documentação principal)
- WhatsApp Business API: https://developers.facebook.com/docs/whatsapp
- Wooba API: https://www.wooba.com.br/developer

