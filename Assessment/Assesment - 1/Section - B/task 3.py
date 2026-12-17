
# Custom Exception
class MaxOrdersExceeded(Exception):
    pass


# Parent Class
class DeliveryAgent:

    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.orders = []

    def assign_order(self, order_id):

        if len(self.orders) >= 5:
            raise MaxOrdersExceeded("Maximum 5 orders allowed!")

        self.orders.append(order_id)
        print("Order assigned:", order_id)

        # File Handling
        file = None
        try:
            file = open("agents_log.txt", "a")
            file.write(f"{self.name} - Order {order_id} Assigned\n")

        except Exception as e:
            print("File Error:", e)

        finally:
            if file:
                file.close()


# Child Class
class SeniorAgent(DeliveryAgent):

    def __init__(self, name, phone, performance_score):
        super().__init__(name, phone)
        self.performance_score = performance_score

    # Method Overriding
    def assign_order(self, order_id):

        print("Performance Score:", self.performance_score)

        try:
            super().assign_order(order_id)

        except MaxOrdersExceeded as e:
            print("Error:", e)

            file = None
            try:
                file = open("agents_log.txt", "a")
                file.write(f"{self.name} - Error: {e}\n")

            except Exception as error:
                print("File Error:", error)

            finally:
                if file:
                    file.close()


# Create Object
agent = SeniorAgent("Riya", "9876543210", 95.5)

# Assign Orders
for i in range(1, 8):
    agent.assign_order(i)

# Display Details
print("\nAgent Name:", agent.name)
print("Phone:", agent.phone)
print("Performance Score:", agent.performance_score)
print("Orders:", agent.orders)
