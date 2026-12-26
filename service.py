async def create_customer(name, email):
    from models import Customer

    customer = Customer(name, email)
    return customer
