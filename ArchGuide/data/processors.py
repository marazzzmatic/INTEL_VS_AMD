import sqlalchemy
from sqlalchemy import orm
from sqlalchemy_serializer import SerializerMixin
from data.db_session import SqlAlchemyBase


class Processor(SqlAlchemyBase, SerializerMixin):
    __tablename__ = "processors"

    id = sqlalchemy.Column(sqlalchemy.Integer, autoincrement=True, primary_key=True)
    name = sqlalchemy.Column(sqlalchemy.String)
    brand = sqlalchemy.Column(sqlalchemy.String)

    # связь с микроархитектурой
    microarchitecture_id = sqlalchemy.Column(
        sqlalchemy.Integer,
        sqlalchemy.ForeignKey("microarchitectures.id"),
        nullable=True
    )
    microarchitecture = orm.relationship(
        "Microarchitecture",
        back_populates="processors"
    )

    # связь со сценариями использования
    use_cases = orm.relationship(
        "UseCase",
        secondary="processors_to_usecases",
        back_populates="processors"
    )

    # характеристики процессора
    cores = sqlalchemy.Column(sqlalchemy.Integer)
    threads = sqlalchemy.Column(sqlalchemy.Integer)
    cache_l3 = sqlalchemy.Column(sqlalchemy.Integer)
    tdp = sqlalchemy.Column(sqlalchemy.Integer)
    price = sqlalchemy.Column(sqlalchemy.Integer)

    year = sqlalchemy.Column(sqlalchemy.Integer)
    base_clock = sqlalchemy.Column(sqlalchemy.Float)
    boost_clock = sqlalchemy.Column(sqlalchemy.Float)
    has_igpu = sqlalchemy.Column(sqlalchemy.Boolean, default=False)
    note = sqlalchemy.Column(sqlalchemy.String)