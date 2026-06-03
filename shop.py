from storage import Storage
from datetime import datetime


class JewelryShop:
    CATEGORIES = ["手链", "项链", "耳环", "戒指", "发饰", "其他"]
    CHANNELS = ["微信", "淘宝", "闲鱼", "线下", "其他"]

    def __init__(self):
        self.storage = Storage()

    def add_product(self, name, category, cost, price, stock):
        if category not in self.CATEGORIES:
            raise ValueError(f"类别必须是以下之一: {', '.join(self.CATEGORIES)}")
        if not isinstance(cost, int) or cost <= 0:
            raise ValueError("成本必须是正整数（单位：分）")
        if not isinstance(price, int) or price <= 0:
            raise ValueError("售价必须是正整数（单位：分）")
        if not isinstance(stock, int) or stock < 0:
            raise ValueError("库存必须是非负整数")
        if self.storage.get_product(name):
            raise ValueError(f"商品 '{name}' 已存在")

        product = {
            "name": name,
            "category": category,
            "cost": cost,
            "price": price,
            "stock": stock,
        }
        self.storage.add_product(name, product)
        return f"已添加商品: {name}"

    def sell(self, product_name, qty, channel, date):
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError("销售数量必须是正整数")
        product = self.storage.get_product(product_name)
        if not product:
            raise ValueError(f"商品 '{product_name}' 不存在")
        if channel not in self.CHANNELS:
            raise ValueError(f"渠道必须是以下之一: {', '.join(self.CHANNELS)}")
        if qty > product["stock"]:
            shortage = qty - product["stock"]
            raise ValueError(f"库存不足，当前库存 {product['stock']} 件，还差 {shortage} 件")

        new_stock = product["stock"] - qty
        self.storage.update_product_stock(product_name, new_stock)

        sale = {
            "product_name": product_name,
            "qty": qty,
            "channel": channel,
            "date": date,
            "price": product["price"],
            "cost": product["cost"],
        }
        self.storage.add_sale(sale)
        return f"已记录销售: {product_name} x {qty}, 剩余库存: {new_stock}"

    def restock(self, product_name, qty):
        if not isinstance(qty, int) or qty <= 0:
            raise ValueError("补货数量必须是正整数")
        product = self.storage.get_product(product_name)
        if not product:
            raise ValueError(f"商品 '{product_name}' 不存在")

        new_stock = product["stock"] + qty
        self.storage.update_product_stock(product_name, new_stock)
        return f"已补货: {product_name} x {qty}, 当前库存: {new_stock}"

    def monthly_profit(self, month):
        sales = self.storage.get_sales()
        channel_sales = {c: {"revenue": 0, "profit": 0} for c in self.CHANNELS}
        total_revenue = 0
        total_profit = 0

        for sale in sales:
            if sale["date"].startswith(month):
                revenue = sale["price"] * sale["qty"]
                profit = (sale["price"] - sale["cost"]) * sale["qty"]
                channel_sales[sale["channel"]]["revenue"] += revenue
                channel_sales[sale["channel"]]["profit"] += profit
                total_revenue += revenue
                total_profit += profit

        result = {
            "month": month,
            "channels": channel_sales,
            "total_revenue": total_revenue,
            "total_profit": total_profit,
        }
        return result

    def bestseller(self, top_n=5):
        sales = self.storage.get_sales()
        product_sales = {}

        for sale in sales:
            name = sale["product_name"]
            product_sales[name] = product_sales.get(name, 0) + sale["qty"]

        sorted_products = sorted(
            product_sales.items(), key=lambda x: x[1], reverse=True
        )[:top_n]

        return sorted_products
