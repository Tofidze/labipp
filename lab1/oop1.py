from datetime import datetime


class User:
    def __init__(self, user_id: int, name: str, phone: str):
        self.user_id = user_id
        self.name = name
        self.phone = phone


class Courier:
    def __init__(self, courier_id: int, name: str, vehicle: str):
        self.courier_id = courier_id
        self.name = name
        self.vehicle = vehicle
        self.is_available = True


class Address:
    def __init__(self, city: str, street: str, house: str):
        self.city = city
        self.street = street
        self.house = house

    def __str__(self):
        return f"{self.city}, {self.street}, {self.house}"


class Order:
    def __init__(self, order_id: int, user: User, address: Address):
        self.order_id = order_id
        self.user = user
        self.address = address
        self.courier = None
        self.created_at = datetime.now()
        self.status = "created"

    def assign_courier(self, courier: Courier):
        self.courier = courier
        self.status = "assigned"
        courier.is_available = False


class DeliveryService:
    def __init__(self, name: str):
        self.name = name
        self.orders = []
        self.couriers = []

    def add_courier(self, courier: Courier):
        self.couriers.append(courier)

    def create_order(self, order: Order):
        self.orders.append(order)

