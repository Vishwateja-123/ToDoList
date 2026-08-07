from admin import Admin
from customer import Customer


def main():
    admin = Admin("admin", "Admin@123")

    while True:
        print("\nWELCOME TO THE TODO LIST APPLICATION!")
        print("1. Admin")
        print("2. Customer")
        print("3. Exit")

        try:
            role_choice = int(
                input("Choose your role: ")
            )
        except ValueError:
            print("Please enter a valid number.")
            continue

        match role_choice:
            case 1:
                print("\nWELCOME TO ADMIN PANEL!")

                username = input(
                    "Enter your username: "
                )
                password = input(
                    "Enter your password: "
                )

                if not admin.authenticate(
                    username,
                    password
                ):
                    print(
                        "Invalid admin username or password."
                    )
                    continue

                print("Authentication successful!")

                while True:
                    print("\nADMIN MENU")
                    print("1. Add Customer")
                    print("2. Delete Customer")
                    print("3. View Customers and Tasks")
                    print("4. Modify Customer")
                    print("5. Exit Admin Panel")

                    try:
                        choice = int(
                            input("Choose an option: ")
                        )
                    except ValueError:
                        print(
                            "Please enter a valid number."
                        )
                        continue

                    match choice:
                        case 1:
                            cid = input(
                                "Enter customer ID: "
                            )
                            cname = input(
                                "Enter customer name: "
                            )
                            customer_username = input(
                                "Enter customer username: "
                            )
                            customer_password = input(
                                "Enter customer password: "
                            )

                            if admin.get_customerById(cid):
                                print(
                                    "Customer ID already exists."
                                )

                            elif admin.get_customerByUsername(
                                customer_username
                            ):
                                print(
                                    "Customer username "
                                    "already exists."
                                )

                            else:
                                customer = Customer(
                                    cid,
                                    cname,
                                    customer_username,
                                    customer_password
                                )

                                admin.add_customer(customer)

                        case 2:
                            cid = input(
                                "Enter customer ID "
                                "to delete: "
                            )

                            if admin.delete_customer(cid):
                                print(
                                    "Customer deleted "
                                    "successfully."
                                )
                            else:
                                print(
                                    "Customer not found."
                                )

                        case 3:
                            customers = (
                                admin.view_customers()
                            )

                            if not customers:
                                print(
                                    "No customers found."
                                )
                                continue

                            print("\nCUSTOMER DETAILS")

                            for customer in customers:
                                print(
                                    "\nCustomer ID:",
                                    customer.get_cid()
                                )
                                print(
                                    "Customer Name:",
                                    customer.get_cname()
                                )
                                print(
                                    "Username:",
                                    customer.get_username()
                                )
                                print("Customer Tasks:")

                                customer.view_tasks()

                        case 4:
                            cid = input(
                                "Enter customer ID "
                                "to modify: "
                            )

                            customer = (
                                admin.get_customerById(cid)
                            )

                            if not customer:
                                print(
                                    "Customer not found."
                                )
                                continue

                            new_cname = input(
                                "Enter new customer name: "
                            )
                            new_username = input(
                                "Enter new username: "
                            )
                            new_password = input(
                                "Enter new password: "
                            )

                            existing_customer = (
                                admin.get_customerByUsername(
                                    new_username
                                )
                            )

                            if (
                                existing_customer
                                and existing_customer
                                is not customer
                            ):
                                print(
                                    "Username already exists."
                                )
                                continue

                            admin.modify_customer(
                                cid,
                                new_cname,
                                new_username,
                                new_password
                            )

                            print(
                                "Customer modified "
                                "successfully."
                            )

                        case 5:
                            print("Exiting admin panel.")
                            break

                        case _:
                            print("Invalid choice.")

            case 2:
                print("\nWELCOME TO CUSTOMER PANEL!")

                username = input(
                    "Enter your username: "
                )
                password = input(
                    "Enter your password: "
                )

                customer = (
                    admin.get_customerByUsername(username)
                )

                if (
                    customer
                    and customer.authenticate(
                        username,
                        password
                    )
                ):
                    print(
                        "Authentication successful!"
                    )

                    while customer.customer_choices():
                        pass
                else:
                    print(
                        "Invalid customer username "
                        "or password."
                    )

            case 3:
                print(
                    "Exiting the application. Goodbye!"
                )
                break

            case _:
                print("Invalid choice.")


if __name__ == "__main__":
    main()