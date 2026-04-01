from sheets import get_info
from purchaser import purchase

if __name__ == "__main__":

    # Getting the input from the user
    vendor_name = input("Enter the vendor name that you want to purchase: ")

    # Getting all the order info from the google sheets
    orders = get_info(vendor_name)

    # Purchasing all the items
    purchase(vendor_name, orders)


