import requests


class ExchangeService:
    API_URL = "https://v6.exchangerate-api.com/v6/bf5da18b40fd912394ccb5cc/latest/PEN"

    def obtener_tasas(self):
        """Obtiene las tasas desde la API y devuelve sólo PEN, EUR y USD."""
        try:
            resp = requests.get(self.API_URL, timeout=5)
            resp.raise_for_status()
            data = resp.json()
            rates = data.get('conversion_rates', {})

            result = {
                'base_code': data.get('base_code', 'PEN'),
                'time_last_update_utc': data.get('time_last_update_utc'),
                'PEN': rates.get('PEN'),
                'EUR': rates.get('EUR'),
                'USD': rates.get('USD')
            }

            return {'success': True, 'data': result}
        except Exception as e:
            return {'success': False, 'error': str(e)}
