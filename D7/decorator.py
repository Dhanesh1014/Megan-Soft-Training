#Automatically displaying notifications before and after placing an order.

def notification(original_func):

    def wrapper():
        print("Processing your order...")
        original_func()
        print("Order confirmation sent")

    return wrapper


@notification
def place_order():
    print("Pizza ordered successfully")


place_order()