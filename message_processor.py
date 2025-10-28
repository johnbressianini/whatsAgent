"""
Processador de mensagens do WhatsApp e lógica de negócio
"""
import re
from typing import Dict, Optional
from datetime import datetime, timedelta


class MessageProcessor:
    def __init__(self, woaba_client, whatsapp_client):
        self.woaba_client = woaba_client
        self.whatsapp_client = whatsapp_client
        self.active_conversations = {}
        
        # Códigos IATA comuns (você pode expandir isso)
        self.city_to_iata = {
            'são paulo': 'GRU',
            'sao paulo': 'GRU',
            'rio de janeiro': 'SDU',
            'rio': 'SDU',
            'brasília': 'BSB',
            'salvador': 'SSA',
            'recife': 'REC',
            'fortaleza': 'FOR',
            'belo horizonte': 'CNF',
            'curitiba': 'CWB',
            'porto alegre': 'POA',
            'manaus': 'MAO',
            'belém': 'BEL',
            'joão pessoa': 'JPA',
            'natal': 'NAT'
        }
    
    def extract_intent(self, message: str) -> Dict:
        """
        Extrai a intenção do usuário da mensagem
        
        Returns:
            Dict com 'intent' (cotação, reserva, cancelamento, etc.) 
            e 'entities' (origem, destino, data, etc.)
        """
        message_lower = message.lower()
        
        intent = 'unknown'
        entities = {}
        
        # Detectar intenção
        if any(word in message_lower for word in ['buscar', 'busca', 'procurar', 'voos', 'passagem']):
            intent = 'search'
        elif any(word in message_lower for word in ['reservar', 'reservar', 'comprar', 'comprar']):
            intent = 'book'
        elif any(word in message_lower for word in ['cancelar', 'cancelamento', 'cancelar']):
            intent = 'cancel'
        elif any(word in message_lower for word in ['status', 'situação', 'andamento']):
            intent = 'status'
        elif any(word in message_lower for word in ['oi', 'olá', 'bom dia', 'boas-vindas']):
            intent = 'greeting'
        
        # Extrair cidades
        for city, iata in self.city_to_iata.items():
            if city in message_lower:
                if 'origem' not in entities and 'de' in message_lower.split(city)[0]:
                    entities['origin'] = iata
                    entities['origin_city'] = city
                else:
                    entities['destination'] = iata
                    entities['destination_city'] = city
        
        # Extrair datas
        date_pattern = r'(\d{1,2})/(\d{1,2})(/(\d{4}))?'
        dates = re.findall(date_pattern, message)
        if dates:
            for date_match in dates:
                day, month = int(date_match[0]), int(date_match[1])
                year = int(date_match[3]) if date_match[3] else datetime.now().year
                
                try:
                    date_obj = datetime(year, month, day)
                    if 'data_ida' not in entities:
                        entities['departure_date'] = date_obj.strftime('%Y-%m-%d')
                    elif 'data_volta' not in entities:
                        entities['return_date'] = date_obj.strftime('%Y-%m-%d')
                except ValueError:
                    pass
        
        # Extrair número de passageiros
        passenger_match = re.search(r'(\d+)\s*(pessoa|passageiro|adulto)', message_lower)
        if passenger_match:
            entities['passengers'] = int(passenger_match.group(1))
        
        return {
            'intent': intent,
            'entities': entities
        }
    
    def process_message(self, from_number: str, message: str) -> str:
        """
        Processa uma mensagem recebida e retorna a resposta apropriada
        
        Args:
            from_number: Número do remetente
            message: Texto da mensagem
        
        Returns:
            Mensagem de resposta
        """
        # Extrair intenção e entidades
        analysis = self.extract_intent(message)
        intent = analysis['intent']
        entities = analysis['entities']
        
        # Gerenciar estado da conversa
        if from_number not in self.active_conversations:
            self.active_conversations[from_number] = {
                'step': 'start',
                'context': {}
            }
        
        conversation = self.active_conversations[from_number]
        
        # Processar por intenção
        if intent == 'greeting':
            return self._handle_greeting(from_number, conversation)
        
        elif intent == 'search':
            return self._handle_search(from_number, message, entities, conversation)
        
        elif intent == 'book':
            return self._handle_book(from_number, message, entities, conversation)
        
        elif intent == 'cancel':
            return self._handle_cancel(from_number, message, entities, conversation)
        
        elif intent == 'status':
            return self._handle_status(from_number, message, entities, conversation)
        
        else:
            return "Desculpe, não entendi. Como posso ajudá-lo? Você pode:\n" \
                   "• Buscar voos\n• Fazer uma reserva\n• Cancelar uma reserva\n• Verificar status de reserva"
    
    def _handle_greeting(self, from_number: str, conversation: Dict) -> str:
        """Lida com cumprimentos"""
        conversation['step'] = 'start'
        return "Olá! Bem-vindo ao assistente de viagens aéreas! 🛫\n\n" \
               "Como posso ajudá-lo hoje?\n" \
               "Você pode:\n" \
               "• Buscar voos disponíveis\n" \
               "• Fazer uma reserva\n" \
               "• Cancelar uma reserva\n" \
               "• Verificar status de reserva"
    
    def _handle_search(self, from_number: str, message: str, entities: Dict, conversation: Dict) -> str:
        """Lida com busca de voos"""
        # Verificar se temos todas as informações necessárias
        if 'origin' not in entities:
            conversation['step'] = 'need_origin'
            return "De qual cidade você deseja partir?"
        
        if 'destination' not in entities:
            conversation['step'] = 'need_destination'
            return "Para qual cidade você deseja viajar?"
        
        if 'departure_date' not in entities:
            conversation['step'] = 'need_date'
            return "Qual a data de partida desejada? (formato: DD/MM/AAAA)"
        
        # Buscar voos
        passengers = entities.get('passengers', 1)
        return_date = entities.get('return_date')
        
        flights = self.woaba_client.search_flights(
            origin=entities['origin'],
            destination=entities['destination'],
            departure_date=entities['departure_date'],
            return_date=return_date,
            passengers=passengers
        )
        
        # Formatar resposta
        if 'error' in flights or not flights.get('flights'):
            return "Desculpe, não encontrei voos disponíveis para essa rota e data. " \
                   "Tente alterar as datas ou verificar outra rota."
        
        response = "🛫 Encontrei os seguintes voos:\n\n"
        
        for idx, flight in enumerate(flights['flights'][:5], 1):  # Mostrar apenas 5 primeiros
            response += f"{idx}. {flight.get('airline', 'N/A')}\n"
            response += f"   Partida: {flight.get('departure_time', 'N/A')}\n"
            response += f"   Preço: R$ {flight.get('price', 0):,.2f}\n\n"
        
        response += "Digite o número do voo para fazer a reserva ou 'buscar' para novas opções."
        conversation['step'] = 'selecting_flight'
        conversation['available_flights'] = flights['flights']
        
        return response
    
    def _handle_book(self, from_number: str, message: str, entities: Dict, conversation: Dict) -> str:
        """Lida com reservas"""
        if conversation['step'] == 'selecting_flight':
            # Selecionar voo da lista
            flight_idx = int(message.strip()) - 1
            
            if 'available_flights' in conversation and flight_idx < len(conversation['available_flights']):
                flight = conversation['available_flights'][flight_idx]
                
                conversation['step'] = 'need_passenger_info'
                return "Vou precisar das seguintes informações para completar a reserva:\n\n" \
                       "Por favor, envie:\n" \
                       "Nome completo (formato: Nome Completo)\n" \
                       "CPF (formato: CPF: XXX.XXX.XXX-XX)\n" \
                       "Data de nascimento (formato: Data: DD/MM/AAAA)\n" \
                       "Email (formato: Email: seu@email.com)\n\n" \
                       "Você pode enviar tudo em uma única mensagem."
        
        # Processar informações do passageiro
        passenger_info = self._extract_passenger_info(message)
        
        if all(key in passenger_info for key in ['name', 'cpf', 'birthdate', 'email']):
            # Completar reserva
            if 'selected_flight' in conversation:
                reservation = self.woaba_client.create_reservation(
                    flight_id=conversation['selected_flight']['id'],
                    passenger_info=passenger_info
                )
                
                if 'error' not in reservation:
                    conversation['reservation_id'] = reservation.get('id')
                    conversation['step'] = 'completed'
                    
                    return f"✅ Reserva confirmada!\n\n" \
                           f"Código da reserva: {reservation.get('code', 'N/A')}\n" \
                           f"Status: {reservation.get('status', 'confirmed')}\n\n" \
                           f"Em breve você receberá o e-mail de confirmação."
                
                return "Desculpe, ocorreu um erro ao processar sua reserva. Tente novamente."
        
        return "Por favor, envie todas as informações necessárias para a reserva."
    
    def _handle_cancel(self, from_number: str, message: str, entities: Dict, conversation: Dict) -> str:
        """Lida com cancelamentos"""
        if 'reservation_id' in conversation:
            result = self.woaba_client.cancel_reservation(conversation['reservation_id'])
            
            if 'error' not in result:
                return "Reserva cancelada com sucesso."
            
            return "Desculpe, ocorreu um erro ao cancelar a reserva."
        
        return "Por favor, envie o código da reserva que deseja cancelar."
    
    def _handle_status(self, from_number: str, message: str, entities: Dict, conversation: Dict) -> str:
        """Lida com verificação de status"""
        # Esta funcionalidade requer implementação adicional na API
        return "Verificação de status em desenvolvimento. Por favor, entre em contato com o suporte."
    
    def _extract_passenger_info(self, message: str) -> Dict:
        """Extrai informações do passageiro da mensagem"""
        info = {}
        
        # Nome
        name_match = re.search(r'Nome:?\s*([A-Za-z\s]+)', message, re.IGNORECASE)
        if name_match:
            info['name'] = name_match.group(1).strip()
        
        # CPF
        cpf_match = re.search(r'CPF:?\s*(\d{3}\.?\d{3}\.?\d{3}-?\d{2})', message)
        if cpf_match:
            info['cpf'] = cpf_match.group(1).strip()
        
        # Data de nascimento
        birthdate_match = re.search(r'Data:?\s*(\d{1,2}/\d{1,2}/\d{4})', message)
        if birthdate_match:
            info['birthdate'] = birthdate_match.group(1)
        
        # Email
        email_match = re.search(r'Email:?\s*([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})', message)
        if email_match:
            info['email'] = email_match.group(1).strip()
        
        return info

