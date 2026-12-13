from model.entity import Admin
from model.repository import CrudRepository
from model.tools.passwords import is_password_hash, verify_password


class AdminService:
    repo = CrudRepository(Admin)

    @classmethod
    def save(cls, admin):
        return cls.repo.save(admin)

    @classmethod
    def edit(cls, admin):
        return cls.repo.edit(admin)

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
    def find_by(cls, find_statement):
        return cls.repo.find_by(find_statement)

    @classmethod
    def find_by_username(cls, username):
        return cls.repo.find_by(Admin.username == username)

    @classmethod
    def find_by_username_password(cls, username, password):
        admin = cls.repo.find_entity_by(Admin.username == username)
        if not admin or not verify_password(password, admin.password):
            return []
        if not is_password_hash(admin.password):
            admin.password = password
            cls.repo.commit_entity(admin)
        return [admin.to_tuple()]

    @classmethod
    def find_by_access_level(cls, access_level):
        return cls.repo.find_by(Admin.access_level == access_level)
