class Product:
    def __init__(self, product_id, name, category, rating):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.rating = rating

    def __str__(self):
        return f"{self.name} ({self.category}) - Rating {self.rating}"