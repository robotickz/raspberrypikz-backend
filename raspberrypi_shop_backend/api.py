from ninja import NinjaAPI

api = NinjaAPI(csrf=False)

api.add_router('/carts/', 'carts.api.router')
api.add_router('/categories/', 'categories.api.router')
api.add_router('/deliveries/', 'deliveries.api.router')
api.add_router('/orders/', 'orders.api.router')
api.add_router('/products/', 'products.api.router')
