import json
import os


class Storage:
    def __init__(self):
        self.file_path = os.path.expanduser("~/.jewelry_shop.json")
        self.data = self._load()

    def _load(self):
        if not os.path.exists(self.file_path):
            return {"products": {}, "sales": []}
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {"products": {}, "sales": []}

    def _save(self):
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    def get_product(self, name):
        return self.data["products"].get(name)

    def add_product(self, name, product):
        self.data["products"][name] = product
        self._save()

    def update_product_stock(self, name, stock):
        self.data["products"][name]["stock"] = stock
        self._save()

    def add_sale(self, sale):
        self.data["sales"].append(sale)
        self._save()

    def get_all_products(self):
        return self.data["products"]

    def get_sales(self):
        return self.data["sales"]
