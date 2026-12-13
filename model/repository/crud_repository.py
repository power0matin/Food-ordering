# model/repository/crud_repository.py
from model.database import session


class CrudRepository:
    def __init__(self, class_name):
        self.class_name = class_name

    def save(self, entity):
        session.add(entity)
        session.commit()
        session.refresh(entity)
        return entity.to_tuple()

    def edit(self, entity):
        session.merge(entity)
        session.commit()
        return entity.to_tuple()

    def remove(self, id):
        entity = session.get(self.class_name, id)
        if entity:
            session.delete(entity)
            session.commit()
            return entity.to_tuple()
        return None

    def find_all(self):
        entity_list = session.query(self.class_name).all()
        return [entity.to_tuple() for entity in entity_list]

    def find_by_id(self, id):
        entity = session.get(self.class_name, id)
        return entity.to_tuple() if entity else None

    def find_by(self, find_statement):
        entity_list = session.query(self.class_name).filter(find_statement).all()
        return [entity.to_tuple() for entity in entity_list]

    def find_entity_by(self, find_statement):
        return session.query(self.class_name).filter(find_statement).first()

    def commit_entity(self, entity):
        session.add(entity)
        session.commit()
        session.refresh(entity)
        return entity.to_tuple()
