class Admin:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.customerList = []

    def authenticate(self, username, password):
        return (
            username == self.username
            and password == self.password
        )

    def get_customerById(self, cid):
        for customer in self.customerList:
            if customer.get_cid() == cid:
                return customer

        return None

    def get_customerByUsername(self, username):
        for customer in self.customerList:
            if customer.get_username() == username:
                return customer

        return None

    def add_customer(self, customer):
        self.customerList.append(customer)
        print("Customer added successfully.")

    def view_customers(self):
        return self.customerList

    def modify_customer(
        self,
        cid,
        new_cname,
        new_username,
        new_password
    ):
        customer = self.get_customerById(cid)

        if customer:
            customer.set_cname(new_cname)
            customer.set_username(new_username)
            customer.set_password(new_password)

        return customer

    def delete_customer(self, cid):
        customer = self.get_customerById(cid)

        if customer:
            self.customerList.remove(customer)
            return True

        return False