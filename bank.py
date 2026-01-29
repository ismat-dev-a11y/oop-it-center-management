import json
from account import Account

class Bank:
    def __init__(self):
        self.accounts = []
        self.load()

    def create_account(self, owner):
        acc = Account(owner)
        self.accounts.append(acc)
        self.save()

    def find_account(self, owner):
        for acc in self.accounts:
            if acc.owner.lower() == owner.lower():
                return acc
        return None


    def save(self):
        data = [acc.to_dict() for acc in self.accounts]
        with open("data.json", "w") as f:
            json.dump(data, f)

    def load(self):
        try:
            with open("data.json", "r") as f:
                data = json.load(f)
                for item in data:
                    self.accounts.append(Account(item["owner"], item["balance"]))
        except:
            pass
