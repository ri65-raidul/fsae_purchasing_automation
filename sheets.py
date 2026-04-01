import gspread
import os
from google.oauth2.service_account import Credentials


def get_info(vendor_name):

    # Variable to store the json file
    CREDS_PATH = os.path.join(os.path.dirname(__file__), "credentials.json")

    creds = Credentials.from_service_account_file(
        CREDS_PATH,
        scopes=[
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive"
            ]
    )

    client = gspread.authorize(creds)
    sheet = client.open("Copy of ARG26 Purchasing").worksheet(vendor_name)
    rows = sheet.get_all_values()

    # Dictionary to store all the data
    orders = []

    for row in rows:
        if row[12] == "FALSE":
            order = {
                "name"    : row[0],
                "item"    : row[4],
                "quantity": row[7],
                "link"    : row[9],
                "ordered" : row[12]
            }
            orders.append(order)

    # for order in orders:
    #     print(order)

    return orders