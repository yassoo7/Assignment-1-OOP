import copy


# Classes

class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self._description = ""
        self._weight = 0
        self._delivery_fee = delivery_fee
        self.destination = destination
        self.description = description
        self.weight = weight

    @property
    def tracking_code(self):
        return self._tracking_code

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if value.strip():
            self._description = value
        else:
            print("Description can't be empty")

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if value > 0:
            self._weight = value
        else:
            print("Weight must be greater than 0")

    @property
    def delivery_fee(self):
        return self._delivery_fee

    @property
    def estimated_cost(self):
        return self._delivery_fee + (self._weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self._delivery_fee = new_fee

    def print_shipment(self):
        print(f"Tracking Code: {self.tracking_code}")
        print(f"Description: {self.description}")
        print(f"Weight: {self.weight}")
        print(f"Delivery Fee: {self.delivery_fee}")
        print(f"Destination: {self.destination.get_full_address()}")
        print(f"Estimated Cost: {self.estimated_cost}")


class DeliveryCenter:
    def __init__(self):
        self._shipments = [None] * 10

    def indexer(self, index, shipment=None):
        if not (0 <= index < 10):
            return None
        if shipment is not None:
            self._shipments[index] = shipment
        return self._shipments[index]

    def __getitem__(self, index):
        return self.indexer(index)

    def __setitem__(self, index, shipment):
        self.indexer(index, shipment)

    def add_shipment(self, shipment):
        for i in range(10):
            if self._shipments[i] is None:
                self._shipments[i] = shipment
                return True
        return False


# main
def main():
    center = DeliveryCenter()

    for i in range(3):
        print(f"\nShipment {i + 1}:")
        code = input("Tracking code: ")
        description = input("Description: ")
        weight = float(input("Weight: "))
        fee = float(input("Delivery fee: "))
        city = input("City: ")
        street = input("Street: ")
        building = int(input("Building number: "))

        address = DeliveryAddress(city, street, building)
        shipment = Shipment(code, description, weight, fee, address)
        center.add_shipment(shipment)

    print("\nAll shipments:")
    for i in range(3):
        center.indexer(i).print_shipment()
        print("-" * 20)

    search_code = input("\nEnter tracking code: ")
    found = False
    for i in range(10):
        shipment = center.indexer(i)
        if shipment is not None and shipment.tracking_code == search_code:
            shipment.print_shipment()
            found = True
            break
    if not found:
        print("Shipment not found")

    print("\nCopy demo:")
    address1 = DeliveryAddress("Cairo", "Tahrir St", 10)
    address2 = copy.copy(address1)
    address2.city = "Alexandria"
    address2.street = "Corniche St"
    address2.building_number = 99
    print("Original:", address1.get_full_address())
    print("Copy:", address2.get_full_address())


main()
