import sqlalchemy
from sqlalchemy_serializer import SerializerMixin
from data.db_session import SqlAlchemyBase


class GlossaryTerm(SqlAlchemyBase, SerializerMixin):
    __tablename__ = "glossary"

    id = sqlalchemy.Column(sqlalchemy.Integer, autoincrement=True, primary_key=True)
    term = sqlalchemy.Column(sqlalchemy.String, nullable=False)  # "IPC"
    definition = sqlalchemy.Column(sqlalchemy.Text, nullable=False)  # развёрнутое определение
    category = sqlalchemy.Column(sqlalchemy.String)  # "Архитектура", "Память", "Частоты", "Производство"
    sort_order = sqlalchemy.Column(sqlalchemy.Integer, default=0)  # ручная сортировка внутри категории
