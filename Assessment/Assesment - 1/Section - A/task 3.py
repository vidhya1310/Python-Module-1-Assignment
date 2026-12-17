# Base class
class DeliveryPartner:

    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.active_orders = []

    # Method to assign order
    def assign_order(self, order):
        self.active_orders.append(order)
        print(self.name, "assigned order:", order)


# Child class
class SeniorPartner(DeliveryPartner):

    def __init__(self, name, phone, performance_score):
        super().__init__(name, phone)
        self.performance_score = performance_score

    # Method overriding
    def assign_order(self, order):
        self.active_orders.append(order)

        print(self.name, "assigned order:", order)
        print("Performance Score:", self.performance_score)

        # Log performance score into a file
        with open("partner_log.txt", "a") as file:
            file.write(
                f"{self.name} - Order: {order}, "
                f"Score: {self.performance_score}\n"
            )


# Create normal delivery partner
partner1 = DeliveryPartner("Rahul", "9876543210")

# Create senior delivery partner
partner2 = SeniorPartner("Amit", "9876543211", 95)

# Assign orders
partner1.assign_order("Order101")
partner2.assign_order("Order102")

print("Normal Partner Orders:", partner1.active_orders)
print("Senior Partner Orders:", partner2.active_orders)