from ToDoList.admin import Admin
from ToDoList.customer import Customer


def test_admin_can_add_and_view_customers():
    admin = Admin("admin", "1234")
    customer = Customer("Alice", "alice@example.com")

    admin.add_customer(customer)

    assert admin.view_customers() == [customer]
    assert admin.customerList[0].name == "Alice"


def test_admin_can_modify_and_delete_customers():
    admin = Admin("admin", "1234")
    admin.add_customer(Customer("Alice", "alice@example.com"))

    updated_customer = admin.modify_customer("Alice", new_name="Alicia", new_email="alicia@example.com")

    assert updated_customer.name == "Alicia"
    assert updated_customer.email == "alicia@example.com"
    assert admin.delete_customer("Alicia") is True
    assert admin.customerList == []
