"""
Aplicação principal - Servidor Flask com Webhook para WhatsApp
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import json
from datetime import datetime

from woaba_client import WoobaClient
from whatsapp_client import WhatsAppClient
from message_processor import MessageProcessor

# Carregar variáveis de ambiente
load_dotenv()

app = Flask(__name__)
CORS(app)

# Inicializar clientes
woaba_client = WoobaClient()
whatsapp_client = WhatsAppClient()
message_processor = MessageProcessor(woaba_client, whatsapp_client)


@app.route('/')
def index():
    """Página inicial"""
    return jsonify({
        'status': 'online',
        'service': 'WhatsApp Wooba Agent',
        'timestamp': datetime.now().isoformat()
    }), 200


@app.route('/webhook', methods=['GET', 'POST'])
def webhook():
    """
    Webhook para receber mensagens do WhatsApp
    """
    
    # Verificação inicial (WhatsApp envia GET para verificar o webhook)
    if request.method == 'GET':
        mode = request.args.get('hub.mode')
        token = request.args.get('hub.verify_token')
        challenge = request.args.get('hub.challenge')
        
        verify_token = os.getenv('WHATSAPP_VERIFY_TOKEN')
        
        if mode == 'subscribe' and token == verify_token:
            print("✅ Webhook verificado com sucesso")
            return challenge, 200
        else:
            return jsonify({'error': 'Token de verificação inválido'}), 403
    
    # Receber mensagens (WhatsApp envia POST)
    elif request.method == 'POST':
        try:
            data = request.get_json()
            
            # Log para debug
            print(f"📨 Mensagem recebida: {json.dumps(data, indent=2)}")
            
            # Processar notificação do WhatsApp
            if 'entry' in data:
                for entry in data['entry']:
                    for change in entry.get('changes', []):
                        value = change.get('value', {})
                        
                        # Processar mensagens
                        if 'messages' in value:
                            for message in value['messages']:
                                from_number = message.get('from')
                                message_body = message.get('text', {}).get('body', '')
                                message_id = message.get('id')
                                
                                # Marcar mensagem como lida
                                whatsapp_client.mark_read(message_id)
                                
                                # Processar mensagem
                                response_text = message_processor.process_message(from_number, message_body)
                                
                                # Enviar resposta
                                whatsapp_client.send_message(from_number, response_text)
                                
                                print(f"📤 Resposta enviada para {from_number}: {response_text}")
                        
                        # Processar status de mensagens (entregas, leituras, etc.)
                        elif 'statuses' in value:
                            for status in value['statuses']:
                                print(f"📊 Status da mensagem: {status.get('status')}")
            
            return jsonify({'status': 'ok'}), 200
        
        except Exception as e:
            print(f"❌ Erro ao processar webhook: {e}")
            return jsonify({'error': str(e)}), 500


@app.route('/send-test', methods=['POST'])
def send_test_message():
    """
    Endpoint para enviar mensagem de teste
    """
    try:
        data = request.get_json()
        to = data.get('to')  # Número no formato: 5511999999999
        message = data.get('message', 'Mensagem de teste')
        
        result = whatsapp_client.send_message(to, message)
        return jsonify(result), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/search-flights', methods=['POST'])
def search_flights_api():
    """
    Endpoint API para buscar voos
    """
    try:
        data = request.get_json()
        
        flights = woaba_client.search_flights(
            origin=data.get('origin'),
            destination=data.get('destination'),
            departure_date=data.get('departure_date'),
            return_date=data.get('return_date'),
            passengers=data.get('passengers', 1)
        )
        
        return jsonify(flights), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/health', methods=['GET'])
def health_check():
    """Verificação de saúde do servidor"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'services': {
            'whatsapp_client': 'configured' if whatsapp_client.access_token else 'not configured',
            'woaba_client': 'configured' if woaba_client.api_key else 'not configured'
        }
    }), 200


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    print("🚀 Iniciando servidor...")
    print(f"📍 Porta: {port}")
    print(f"🔧 Debug: {debug}")
    print(f"\n📝 Configure as variáveis de ambiente no arquivo .env")
    print(f"\n🔗 Webhook URL: http://seu-servidor.com/webhook")
    
    app.run(host='0.0.0.0', port=port, debug=debug)

