from flask import Blueprint, jsonify, request
from services.AccountService import AccountService

api = Blueprint('account_controller', '__name__')
service = AccountService()

@api.route("/reset", methods=['POST'])
def reset():
    service.reset()
    return "", 200

@api.route("/event", methods=['POST'])
def event_controller():
    payload = request.get_json()
    result = service.handle_event(payload)
    
    if result is None:
        return jsonify({'message': 'Event type unknown'}), 400
    
    return jsonify({'destination': result}), 200

@api.route("/balance", methods=['GET'])
def balance_controller(data=None):
     
    data = request.args.get('account_id')
    balance = service.get_balance(data)
    
    if balance is not None:
        response = balance
        status_code = 200
    else:
        response = None
        status_code = 404
    
    return jsonify({'balance': response}), status_code