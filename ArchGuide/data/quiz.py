import datetime
import sqlalchemy
from sqlalchemy import orm
from data.db_session import SqlAlchemyBase


class QuizResult(SqlAlchemyBase):
    __tablename__ = "quiz_results"

    id = sqlalchemy.Column(sqlalchemy.Integer, autoincrement=True, primary_key=True)
    user_id = sqlalchemy.Column(sqlalchemy.Integer, sqlalchemy.ForeignKey("users.id"), nullable=True)
    user = orm.relationship("User", back_populates="quiz_results")

    answers_json = sqlalchemy.Column(sqlalchemy.Text)  # JSON: {question_id: answer_id}

    recommended_arch_id = sqlalchemy.Column(
        sqlalchemy.Integer, sqlalchemy.ForeignKey("microarchitectures.id")
    )
    recommended_arch = orm.relationship("Microarchitecture")

    recommended_processor_id = sqlalchemy.Column(
        sqlalchemy.Integer, sqlalchemy.ForeignKey("processors.id")
    )
    recommended_processor = orm.relationship("Processor")

    explanation = sqlalchemy.Column(sqlalchemy.Text)
    created_at = sqlalchemy.Column(sqlalchemy.DateTime, default=datetime.datetime.now)
