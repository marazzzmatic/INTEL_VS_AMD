import sqlalchemy
from sqlalchemy import orm
from sqlalchemy_serializer import SerializerMixin
from data.db_session import SqlAlchemyBase


class Microarchitecture(SqlAlchemyBase, SerializerMixin):
    __tablename__ = "microarchitectures"

    id = sqlalchemy.Column(sqlalchemy.Integer, autoincrement=True, primary_key=True)
    name = sqlalchemy.Column(sqlalchemy.String, nullable=False)
    brand = sqlalchemy.Column(sqlalchemy.String, nullable=False)
    slug = sqlalchemy.Column(sqlalchemy.String, unique=True)

    year = sqlalchemy.Column(sqlalchemy.Integer)
    process_node = sqlalchemy.Column(sqlalchemy.String)
    ipc_gain = sqlalchemy.Column(sqlalchemy.Float)
    key_innovation = sqlalchemy.Column(sqlalchemy.String)
    description = sqlalchemy.Column(sqlalchemy.Text)

    # обратные связи
    processors = orm.relationship("Processor", back_populates="microarchitecture")
    use_cases = orm.relationship(
        "UseCase",
        secondary="microarchitectures_to_usecases",
        back_populates="microarchitectures",
    )
