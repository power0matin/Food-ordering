from model.entity import Customer
from model.repository import CrudRepository
from model.tools.passwords import is_password_hash, verify_password


class CustomerService:
    repo = CrudRepository(Customer)

    @classmethod
    def save(cls, customer):
        return cls.repo.save(customer)

    @classmethod
    def edit(cls, customer):
        return cls.repo.edit(customer)

    @classmethod
    def remove(cls, id):
        return cls.repo.remove(id)

    @classmethod
    def find_all(cls):
        return cls.repo.find_all()

    @classmethod
    def find_by_id(cls, id):
        return cls.repo.find_by_id(id)

    @classmethod
    def find_by_username(cls, username):
        return cls.repo.find_by(Customer.username == username)

    @classmethod
    def find_by_username_and_password(cls, username, password):
        customer = cls.repo.find_entity_by(Customer.username == username)
        if not customer or not verify_password(password, customer.password):
            return []
        if not is_password_hash(customer.password):
            customer.password = password
            cls.repo.commit_entity(customer)
        return [customer.to_tuple()]
