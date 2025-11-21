from flask import Blueprint, render_template, flash
from app.services.exchange_service import ExchangeService

exchange_bp = Blueprint('exchange', __name__)
exchange_service = ExchangeService()


@exchange_bp.route('/exchange')
def index():
    """Mostrar tasas de cambio para PEN, EUR y USD (base PEN)."""
    resp = exchange_service.obtener_tasas()
    if not resp['success']:
        flash('No se pudo obtener las tasas: ' + resp.get('error', ''), 'error')
        tasas = {}
    else:
        tasas = resp['data']

    return render_template('exchange/index.html', tasas=tasas)
