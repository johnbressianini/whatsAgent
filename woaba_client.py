"""
Cliente da API Wooba para reservas de voos
"""
import requests
import os
from typing import Dict, List, Optional
from datetime import datetime


class WoobaClient:
    def __init__(self):
        self.base_url = os.getenv('WOABA_BASE_URL', 'https://api.wooba.com.br')
        self.api_key = os.getenv('WOABA_API_KEY')
        self.api_secret = os.getenv('WOABA_API_SECRET')
        self.headers = {
            'Content-Type': 'application/json',
            'X-API-Key': self.api_key,
            'X-API-Secret': self.api_secret
        }
    
    def search_flights(self, origin: str, destination: str, 
                      departure_date: str, return_date: Optional[str] = None,
                      passengers: int = 1) -> Dict:
        """
        Busca voos disponíveis
        
        Args:
            origin: Código IATA da origem (ex: 'GRU' para São Paulo)
            destination: Código IATA do destino (ex: 'RIO' para Rio de Janeiro)
            departure_date: Data de ida (formato: YYYY-MM-DD)
            return_date: Data de volta (formato: YYYY-MM-DD) - opcional
            passengers: Número de passageiros
        
        Returns:
            Dict com os resultados da busca
        """
        try:
            endpoint = f"{self.base_url}/api/v1/flights/search"
            payload = {
                'origin': origin.upper(),
                'destination': destination.upper(),
                'departure_date': departure_date,
                'return_date': return_date,
                'adults': passengers,
                'cabin_class': 'economy'
            }
            
            response = requests.post(endpoint, json=payload, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Erro ao buscar voos: {e}")
            return {'error': str(e), 'flights': []}
    
    def get_flight_details(self, flight_id: str) -> Dict:
        """
        Obtém detalhes de um voo específico
        
        Args:
            flight_id: ID do voo
        
        Returns:
            Dict com os detalhes do voo
        """
        try:
            endpoint = f"{self.base_url}/api/v1/flights/{flight_id}"
            response = requests.get(endpoint, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Erro ao obter detalhes do voo: {e}")
            return {'error': str(e)}
    
    def create_reservation(self, flight_id: str, passenger_info: Dict) -> Dict:
        """
        Cria uma reserva de voo
        
        Args:
            flight_id: ID do voo
            passenger_info: Informações do passageiro
        
        Returns:
            Dict com os detalhes da reserva
        """
        try:
            endpoint = f"{self.base_url}/api/v1/reservations"
            payload = {
                'flight_id': flight_id,
                'passenger': passenger_info
            }
            
            response = requests.post(endpoint, json=payload, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Erro ao criar reserva: {e}")
            return {'error': str(e)}
    
    def confirm_booking(self, reservation_id: str) -> Dict:
        """
        Confirma uma reserva existente
        
        Args:
            reservation_id: ID da reserva
        
        Returns:
            Dict com a confirmação da reserva
        """
        try:
            endpoint = f"{self.base_url}/api/v1/reservations/{reservation_id}/confirm"
            response = requests.post(endpoint, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Erro ao confirmar reserva: {e}")
            return {'error': str(e)}
    
    def cancel_reservation(self, reservation_id: str) -> Dict:
        """
        Cancela uma reserva
        
        Args:
            reservation_id: ID da reserva
        
        Returns:
            Dict com a confirmação do cancelamento
        """
        try:
            endpoint = f"{self.base_url}/api/v1/reservations/{reservation_id}/cancel"
            response = requests.post(endpoint, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Erro ao cancelar reserva: {e}")
            return {'error': str(e)}

