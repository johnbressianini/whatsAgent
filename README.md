# WhatsApp Woaba Agent 🤖✈️

Agente inteligente que integra WhatsApp Business com a API da Wooba para reservas automáticas de voos aéreos.

## 📋 Funcionalidades

- ✅ Recebe mensagens do WhatsApp
- 🔍 Busca voos disponíveis
- 📝 Processa reservas de voos
- 🗑️ Gerencia cancelamentos
- 📊 Status de reservas
- 💬 Interface conversacional natural

## 🚀 Configuração

### Pré-requisitos

- Python 3.8+
- Conta WhatsApp Business API (Meta for Developers)
- Credenciais da API Wooba

### Instalação

1. Clone ou baixe o projeto:

```bash
cd whatsapp-woaba-agent
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Configure as variáveis de ambiente:

Copie o arquivo `.env` e preencha com suas credenciais:

```bash
cp .env .env.local
```

Edite o arquivo `.env.local`:

```env
# WhatsApp Business API
WHATSAPP_API_URL=https://graph.facebook.com/v18.0
WHATSAPP_ACCESS_TOKEN=seu_token_aqui
WHATSAPP_PHONE_NUMBER_ID=seu_id_de_telefone
WHATSAPP_VERIFY_TOKEN=seu_token_de_verificacao

# Wooba API
WOABA_BASE_URL=https://api.wooba.com.br
WOABA_API_KEY=sua_chave_api
WOABA_API_SECRET=seu_secret_api

# Flask
FLASK_APP=app.py
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5000
```

## 📱 Configuração do WhatsApp Business

### 1. Criar App no Meta for Developers

1. Acesse https://developers.facebook.com/
2. Crie um novo aplicativo
3. Adicione o produto "WhatsApp"
4. Complete a configuração

### 2. Configurar Webhook

1. No console do Meta, vá em "WhatsApp" > "Configuration"
2. Adicione a URL do webhook: `https://seu-servidor.com/webhook`
3. Adicione o token de verificação (mesmo do arquivo `.env`)
4. Ative os eventos:
   - `messages`
   - `message_deliveries`
   - `message_reads`

### 3. Obter Credenciais

1. **Access Token**: WhatsApp > Configuration > Temporary Token (copie e salve)
2. **Phone Number ID**: WhatsApp > Configuration > From (pegar o ID)
3. **Verify Token**: Crie um token personalizado e use no webhook

## 🏗️ Estrutura do Projeto

```
whatsapp-woaba-agent/
├── app.py                  # Servidor Flask principal
├── woaba_client.py         # Cliente da API Wooba
├── whatsapp_client.py      # Cliente WhatsApp Business API
├── message_processor.py    # Processador de mensagens e lógica
├── requirements.txt        # Dependências Python
├── .env                   # Configurações (exemplo)
└── README.md              # Este arquivo
```

## 🏃 Execução

Inicie o servidor:

```bash
python app.py
```

O servidor estará rodando em `http://localhost:5000`

## 📞 Como Usar

### Para Usuários do WhatsApp

Envie mensagens para o número configurado:

```
👤 Usuário: Oi
🤖 Bot: Olá! Bem-vindo ao assistente de viagens aéreas! 🛫
        Como posso ajudá-lo hoje?...

👤 Usuário: Quero buscar voos
🤖 Bot: De qual cidade você deseja partir?

👤 Usuário: São Paulo
🤖 Bot: Para qual cidade você deseja viajar?

👤 Usuário: Rio de Janeiro
🤖 Bot: Qual a data de partida desejada? (formato: DD/MM/AAAA)

👤 Usuário: 15/12/2024
🤖 Bot: 🛫 Encontrei os seguintes voos:
        ...
```

## 🔌 APIs

### Webhook do WhatsApp

- **Endpoint**: `/webhook`
- **Método**: GET (verificação) e POST (mensagens)
- **Uso**: Configurar no painel do Meta for Developers

### Buscar Voos

- **Endpoint**: `/search-flights`
- **Método**: POST
- **Body**:
```json
{
  "origin": "GRU",
  "destination": "SDU",
  "departure_date": "2024-12-15",
  "return_date": "2024-12-20",
  "passengers": 1
}
```

### Enviar Mensagem de Teste

- **Endpoint**: `/send-test`
- **Método**: POST
- **Body**:
```json
{
  "to": "5511999999999",
  "message": "Mensagem de teste"
}
```

### Health Check

- **Endpoint**: `/health`
- **Método**: GET
- **Retorno**: Status dos serviços

## 🔧 Funcionalidades do Agente

### 1. Busca de Voos

O agente entende mensagens como:
- "Quero buscar voos de São Paulo para Rio"
- "Buscar passagens de ida e volta"
- "Procurar voos para 15/12/2024"

### 2. Reserva de Voos

Fluxo de conversa para reservas:
1. Seleção do voo
2. Coleta de informações do passageiro
3. Confirmação da reserva

### 3. Cancelamento

- "Cancelar minha reserva"
- Fornecer código da reserva

### 4. Status

- Verificar status de reservas ativas
- Histórico de compras

## 🌐 Deploy

### Opções de Hospedagem

- **Heroku**: Deploy simples com Git
- **Railway**: Integração contínua
- **Digital Ocean**: App Platform
- **AWS**: Elastic Beanstalk ou EC2
- **Azure**: App Service
- **Google Cloud**: Cloud Run

### Exemplo - Deploy no Heroku

```bash
# Instalar Heroku CLI
# Login
heroku login

# Criar app
heroku create whatsapp-woaba-agent

# Configurar variáveis de ambiente
heroku config:set WHATSAPP_ACCESS_TOKEN=seu_token
heroku config:set WHATSAPP_PHONE_NUMBER_ID=seu_id
# ... outras variáveis

# Deploy
git push heroku main
```

### Exemplo - Deploy no Railway

1. Importe o repositório no Railway
2. Configure as variáveis de ambiente
3. O deploy é automático!

## 🛠️ Desenvolvimento

### Testar Localmente com ngrok

Para testar localmente com o WhatsApp:

1. Instale o ngrok:
```bash
brew install ngrok  # macOS
# ou baixe de https://ngrok.com/download
```

2. Inicie o ngrok:
```bash
ngrok http 5000
```

3. Use a URL pública do ngrok no webhook do WhatsApp

## 📝 Documentação da API Wooba

Consulte a documentação oficial: https://documenter.getpostman.com/view/23357974/2s7YYvbhkK

## ⚠️ Segurança

- ⚠️ **NUNCA** commite o arquivo `.env` no repositório
- ✅ Use variáveis de ambiente em produção
- ✅ Implemente autenticação para endpoints administrativos
- ✅ Valide todos os inputs do usuário
- ✅ Use HTTPS em produção

## 🐛 Troubleshooting

### Erro: "Token de verificação inválido"

- Verifique se o `WHATSAPP_VERIFY_TOKEN` está correto no `.env`
- Verifique se o token está correto no painel do Meta

### Erro: "Cannot POST /webhook"

- Verifique se o servidor está rodando
- Verifique se a URL do webhook está configurada corretamente
- Teste com `ngrok` para localhost

### Mensagens não são recebidas

- Verifique os logs do servidor
- Verifique se os eventos estão ativados no webhook
- Verifique se o número de telefone está verificado

## 📄 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues e pull requests.

## 📞 Suporte

Para suporte e dúvidas:
- Abra uma issue no GitHub
- Consulte a documentação da API Wooba
- Consulte a documentação do WhatsApp Business API

## 🙏 Agradecimentos

- Wooba pela API de reservas
- Meta/WhatsApp pela WhatsApp Business API

