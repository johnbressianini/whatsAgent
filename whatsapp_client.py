"""
Cliente da API do WhatsApp Business
"""
import requests
import os
from typing import Dict


class WhatsAppClient:
    def __init__(self):
        self.api_url = os.getenv('WHATSAPP_API_URL', 'https://graph.facebook.com/v18.0')
        self.access_token = os.getenv('WHATSAPP_ACCESS_TOKEN')
        self.phone_number_id = os.getenv('WHATSAPP_PHONE_NUMBER_ID')
        self.verify_token = os.getenv('WHATSAPP_VERIFY_TOKEN')
        
        self.headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }
    
    def send_message(self, to: str, message: str) -> Dict:
        """
        Envia uma mensagem de texto
        
        Args:
            to: Número de telefone do destinatário (ex: 5511999999999)
            message: Texto da mensagem
        
        Returns:
            Dict com a resposta da API
        """
        try:
            url = f"{self.api_url}/{self.phone_number_id}/messages"
            payload = {
                'messaging_product': 'whatsapp',
                'to': to,
                'type': 'text',
                'text': {
                    'body': message
                }
            }
            
            response = requests.post(url, json=payload, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Erro ao enviar mensagem: {e}")
            return {'error': str(e)}
    
    def send_template(self, to: str, template_name: str, parameters: list = None) -> Dict:
        """
        Envia uma mensagem de template
        
        Args:
            to: Número de telefone do destinatário
            template_name: Nome do template aprovado
            parameters: Lista de parâmetros para o template
        
        Returns:
            Dict com a resposta da API
        """
        try:
            url = f"{self.api_url}/{self.phone_number_id}/messages"
            payload = {
                'messaging_product': 'whatsapp',
                'to': to,
                'type': 'template',
                'template': {
                    'name': template_name,
                    'language': {
                        'code': 'pt_BR'
                    }
                }
            }
            
            if parameters:
                payload['template']['components'] = [
                    {
                        'type': 'body',
                        'parameters': [{'type': 'text', 'text': p} for p in parameters]
                    }
                ]
            
            response = requests.post(url, json=payload, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Erro ao enviar template: {e}")
            return {'error': str(e)}
    
    def send_interactive_message(self, to: str, message: str, buttons: list = None) -> Dict:
        """
        Envia uma mensagem interativa com botões
        
        Args:
            to: Número de telefone do destinatário
            message: Texto da mensagem
            buttons: Lista de botões (máximo 3)
        
        Returns:
            Dict com a resposta da API
        """
        try:
            url = f"{self.api_url}/{self.phone_number_id}/messages"
            payload = {
                'messaging_product': 'whatsapp',
                'to': to,
                'type': 'interactive',
                'interactive': {
                    'type': 'button',
                    'body': {
                        'text': message
                    },
                    'action': {
                        'buttons': buttons[:3]  # Máximo de 3 botões
                    }
                }
            }
            
            response = requests.post(url, json=payload, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Erro ao enviar mensagem interativa: {e}")
            return {'error': str(e)}
    
    def mark_read(self, message_id: str) -> Dict:
        """
        Marca uma mensagem como lida
        
        Args:
            message_id: ID da mensagem
        
        Returns:
            Dict com a resposta da API
        """
        try:
            url = f"{self.api_url}/{self.phone_number_id}/messages"
            payload = {
                'messaging_product': 'whatsapp',
                'status': 'read',
                'message_id': message_id
            }
            
            response = requests.post(url, json=payload, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Erro ao marcar mensagem como lida: {e}")
            return {'error': str(e)}

