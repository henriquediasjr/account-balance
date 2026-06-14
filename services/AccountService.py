class AccountService:
    
    #Initializing accounts dict
    def __init__(self):
        self.accounts = {
            '100': {'balance': 20},
            '200': {'balance': 0},
        }
    
    def reset(self):
        """
        ### Reset the accounts to their initial state.
        """
        self.accounts = {}
        
    def update_balance(self, account_id, amount, event_type):
        if event_type == 'sum':
            self.accounts[account_id]['balance'] += amount 
        elif event_type == 'decrease':
            self.accounts[account_id]['balance'] -= amount
        
    def get_balance(self, account_id):
        """
        ### Look up for the account in accounts dict returning None if not found
        """
        return self.accounts.get(account_id, {}).get("balance", None)
        
    def handle_event(self, event):
        """
        ### Handle the event by updating the accounts dict accordingly
        """
        
        method = getattr(self, event['type'].strip().lower(), None)

        if method is None:
            return 'EVENT_TYPE_ERROR'

        return method(event)
        
    def deposit(self, payload):
        """
        ### deposit amount to the account
        """
        
        account_destination = payload['destination']
        amount = payload['amount']
        
        if account_destination not in self.accounts:
            self.accounts[account_destination] = {'balance': 0}
        
        # self.accounts[account_destination]['balance'] += amount
        self.update_balance(
            account_id=account_destination,
            amount=amount,
            event_type='sum'   
        )
        
        return {
            'destination': {
                'id': account_destination,
                'balance': self.accounts[account_destination]['balance']
            }
        } 
        
    def withdraw(self, payload):
        """
        ### withdraw amount from the account
        """
        
        #{"type":"withdraw", "origin":"200", "amount":10}
        account_origin = payload['origin']
        amount = payload['amount']
        
        if account_origin not in self.accounts:
            return 'ACCOUNT_NOT_FOUND'
        
        
        #validate balance
        current_balance = self.get_balance(account_origin)
        if current_balance - amount < 0:
            return 'BALANCE_AMOUNT_ERROR'
        else:
            self.update_balance(
                account_id=account_origin,
                amount=amount,
                event_type='decrease'   
            )
            
            return {
                'origin': {
                    'id': account_origin,
                    'balance': self.get_balance(account_origin)
                }
            }

    def transfer(self, payload):
        """
        ### transfer amount from an account to another
        """
        destination = payload['destination']
        origin = payload['origin']
        amount = payload['amount']
        
        #validate origin here
        if not origin in self.accounts:
            return 'ACCOUNT_NOT_FOUND'
        
        if destination not in self.accounts:
            self.accounts[destination] = {'balance': 0}
        
        #remove from origin
        self.update_balance(
            account_id=origin,
            amount=amount,
            event_type='decrease'   
        )
        
        #add on destination
        self.update_balance(
            account_id=destination,
            amount=amount,
            event_type='sum'   
        )
        
        return {
            'origin': {
                'id': origin,
                'balance': self.get_balance(origin)
            },
            'destination': {
                'id': destination,
                'balance': self.get_balance(destination)
            }
        }