import sqlalchemy
from sqlalchemy import orm
from sqlalchemy_serializer import SerializerMixin
from data.db_session import SqlAlchemyBase


# ассоциативные таблицы
# между микроархитектурой и сценарием
microarchitectures_to_usecases = sqlalchemy.Table(
    "microarchitectures_to_usecases",
    SqlAlchemyBase.metadata,
    sqlalchemy.Column("microarchitecture_id", sqlalchemy.Integer,
                      sqlalchemy.ForeignKey("microarchitectures.id")),
    sqlalchemy.Column("usecase_id", sqlalchemy.Integer,
                      sqlalchemy.ForeignKey("usecases.id")),
)

# между конкретным процессором и сценарием, с оценкой пригодности
processors_to_usecases = sqlalchemy.Table(
    "processors_to_usecases",
    SqlAlchemyBase.metadata,
    sqlalchemy.Column("processor_id", sqlalchemy.Integer,
                      sqlalchemy.ForeignKey("processors.id")),
    sqlalchemy.Column("usecase_id", sqlalchemy.Integer,
                      sqlalchemy.ForeignKey("usecases.id")),
    sqlalchemy.Column("suitability", sqlalchemy.Integer, default=3),  # 1–5, для фильтра сравнения
)


class UseCase(SqlAlchemyBase, SerializerMixin):
    __tablename__ = "usecases"

    id = sqlalchemy.Column(sqlalchemy.Integer, autoincrement=True, primary_key=True)
    name = sqlalchemy.Column(sqlalchemy.String, nullable=False)  # "Игры", "Рендеринг"
    slug = sqlalchemy.Column(sqlalchemy.String, unique=True)  # "gaming", "rendering"
    description = sqlalchemy.Column(sqlalchemy.String)  # одна строка для карточки
    icon = sqlalchemy.Column(sqlalchemy.String)  # emoji или класс иконки, для UI

    microarchitectures = orm.relationship(
        "Microarchitecture",
        secondary=microarchitectures_to_usecases,
        back_populates="use_cases",
    )
    processors = orm.relationship(
        "Processor",
        secondary=processors_to_usecases,
        back_populates="use_cases",
    )
