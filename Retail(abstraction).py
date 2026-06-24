from abc import ABC, abstractmethod

class DeliveryService(ABC):

    @abstractmethod
    def deliver(self, order_id):
        pass

class HomeDelivery(DeliveryService):

    def deliver(self, order_id):
        print(f"Order {order_id} delivered to customer address")

class StorePickup(DeliveryService):

    def deliver(self, order_id):
        print(f"Order {order_id} ready for store pickuo")

orders = [HomeDelivery(), StorePickup()]

for order in orders:
    order.deliver(12345)
    