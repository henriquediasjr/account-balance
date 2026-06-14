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
        
        
    def get_balance(self, account_id):
        """
        ### Look up for the account in accounts dict returning None if not found
        """
        return self.accounts.get(account_id, {}).get("balance", None)
        
    def handle_event(self, event):
        """
        ### Handle the event by updating the accounts dict accordingly
        """
        
        method = getattr(self, event['type'], None)

        if method is None:
            return None

        return method(event)
        
        
    def deposit(self, payload):
        """
        ### deposit amount to the account
        """
        
        account_destination = payload['destination']
        amount = payload['amount']
        
        if account_destination not in self.accounts:
            self.accounts[account_destination] = {'balance': 0}
        
        self.accounts[account_destination]['balance'] += amount
        
        response = {
            'id': account_destination,
            'balance': self.accounts[account_destination]['balance']
        }
        
        return response
        
        
        
        