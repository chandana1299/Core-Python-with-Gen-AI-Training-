#given task that  cisco is the main stream company where it is finding various vendors to sell various products at various prices 
# for example Cisco may find Vendor A selling Laptops at $1000 and Vendor B selling Laptops at $950
# Cisco can then choose the vendor offering the best price for the required product
#ensure create a program using class to represent vendors and their product prices and find the best price for Cisco and also a create a log file to store the transactions
# Define a class for Vendor with attributes for vendor name, product, and price using compilance testing
# also add gst



import time

class product_test:
    def __init__(self, vName, vGST):
        self.vName = vName
        self.vGST = vGST
        print(f"Vendor - {self.vName} Enrollment is Done")

    def billing(self, pName, pCost=0.0, pQty=1):
        self.pName = pName
        self.pCost = pCost
        self.pQty = pQty

        self.total = self.pCost * self.pQty
        self.tax = self.total * 0.18
        self.gs = self.total + self.tax

        with open("product_info.log", "a") as wobj:
            wobj.write(
                f"Vendor: {self.vName}\t GST: {self.vGST}\t"
                f"Product: {self.pName}\t"
                f"Total Cost: ${self.gs:.2f}\t"
                f"Billing Date: {time.ctime()}\n"
            )


# Create vendor objects
v1 = product_test("Vendor A", "18%")
v2 = product_test("Vendor B", "18%")
v3 = product_test("Vendor C", "18%")

# Product billing
product = input("Enter product name: ")
qty = int(input("Enter quantity: "))

v1.billing(product, 1000, qty)
v2.billing(product, 950, qty)
v3.billing(product, 1100, qty)

# Find best vendor (before GST, since GST rate is same)
vendors = [v1, v2, v3]
prices = [1000, 950, 1100]

best = prices.index(min(prices))

print("\nBest Vendor:", vendors[best].vName)
print("Best Price: $", prices[best])
print("Total with GST: $", prices[best] * qty * 1.18)
print("Transaction logged successfully!")
