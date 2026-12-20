# ВОПРОСЫ К КВИЗУ (РАСШИРИТЬ)

QUESTIONS = [
    {
        "id": "task",
        "text": "Что вы делаете на компьютере чаще всего?",
        "answers": [
            {"id": "gaming",    "text": "Игры", "usecase": "gaming",    "weight": 3},
            {"id": "rendering", "text": "Рендеринг / монтаж", "usecase": "rendering", "weight": 3},
            {"id": "coding",    "text": "Разработка / компиляция", "usecase": "coding",    "weight": 3},
            {"id": "office",    "text": "Офис и браузер", "usecase": "office",    "weight": 3},
            {"id": "ai",        "text": "ИИ / Машинное обучение", "usecase": "ai",        "weight": 3},
        ],
    },
    {
        "id": "budget",
        "text": "Какой бюджет на процессор?",
        "answers": [
            {"id": "low",  "text": "до 15 000 ₽", "usecase": "office",  "weight": 2},
            {"id": "mid",  "text": "15 000 – 35 000 ₽", "usecase": None,    "weight": 0},
            {"id": "high", "text": "свыше 35 000 ₽", "usecase": None,     "weight": 0},
        ],
    },
    {
        "id": "power",
        "text": "Насколько важна энергоэффективность?",
        "answers": [
            {"id": "very", "text": "Очень важна (тихий/компактный ПК)", "usecase": "office", "weight": 2},
            {"id": "normal", "text": "Не критична", "usecase": None, "weight": 0},
        ],
    },
    {
        "id": "upgrade",
        "text": "Планируете обновляться через 3–4 года?",
        "answers": [
            {"id": "yes", "text": "Да, хочу оставить платформу", "usecase": "coding", "weight": 1},
            {"id": "no",  "text": "Нет, беру надолго", "usecase": None,     "weight": 0},
        ],
    },
]


# логика расчета рекомендации процессора
def calculate_recommendation(answers):
    from data import db_session
    from data.microarchitectures import Microarchitecture
    from data.usecases import UseCase, processors_to_usecases

    scores = {}
    for q in QUESTIONS:
        chosen = answers.get(q['id'])
        for a in q['answers']:
            if a['id'] == chosen and a.get('usecase'):
                scores[a['usecase']] = scores.get(a['usecase'], 0) + a['weight']

    if not scores:
        scores['office'] = 1

    top_uc_slug = max(scores, key=scores.get)

    db_sess = db_session.create_session()
    uc = db_sess.query(UseCase).filter(UseCase.slug == top_uc_slug).first()

    best_arch, best_proc, best_score = None, None, -1

    for arch in db_sess.query(Microarchitecture).all():
        for p in arch.processors:
            row = db_sess.execute(
                processors_to_usecases.select().where(
                    processors_to_usecases.c.processor_id == p.id,
                    processors_to_usecases.c.usecase_id == uc.id,
                )
            ).first()
            score = row.suitability if row else 0
            if score > best_score:
                best_score = score
                best_arch = arch
                best_proc = p

    if not best_arch:
        return None, None, "Не удалось подобрать вариант — попробуйте пройти опрос ещё раз."

    explanation = (
        f"Для сценария «{uc.name}» лучше всего подходит архитектура "
        f"{best_arch.name} ({best_arch.brand}, {best_arch.year}). "
        f"Ключевая особенность — {best_arch.key_innovation}. "
        f"Конкретная рекомендация: {best_proc.name}."
    )
    return best_arch, best_proc, explanation
