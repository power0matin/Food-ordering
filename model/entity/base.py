from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    def _safe_values(self):
        values = {}
        for column in self.__table__.columns:
            value = getattr(self, column.name)
            if column.name.lower() in {"password", "password_hash"}:
                value = None
            values[column.name] = value
        return values

    def __repr__(self):
        return str(self._safe_values())

    def to_tuple(self):
        return tuple(self._safe_values().values())
