from flask import Flask, render_template, request, abort, redirect, url_for
from data import db_session
from data.microarchitectures import Microarchitecture
from data.processors import Processor
from data.usecases import UseCase, processors_to_usecases
from data.glossary import GlossaryTerm
from data.quiz_logic import QUESTIONS, calculate_recommendation

app = Flask(__name__)
app.config['SECRET_KEY'] = 'change-me-in-production'
db_session.global_init('database/arch_guide.db')


# главная страница
@app.route('/')
@app.route('/index')
@app.route('/index/')
def index():
    return render_template('index.html')


# страница списка архитектур по бренду
@app.route('/intel')
def intel():
    return arch_list('intel')


@app.route('/amd')
def amd():
    return arch_list('amd')


@app.route('/brand/<brand>')
def arch_list(brand):
    db_sess = db_session.create_session()
    archs = (
        db_sess.query(Microarchitecture)
        .filter(Microarchitecture.brand.ilike(brand))
        .order_by(Microarchitecture.year)
        .all()
    )
    return render_template('arch_list.html', archs=archs, brand=brand)


# страница конкретной архитектуры
@app.route('/arch/<slug>')
def arch_detail(slug):
    db_sess = db_session.create_session()
    arch = db_sess.query(Microarchitecture).filter(Microarchitecture.slug == slug).first()
    if not arch:
        abort(404)
    return render_template('arch_detail.html', arch=arch)


@app.route('/arch/<slug>/add-processor', methods=['GET', 'POST'])
def add_processor(slug):
    db_sess = db_session.create_session()
    arch = db_sess.query(Microarchitecture).filter(Microarchitecture.slug == slug).first()
    if not arch:
        abort(404)

    if request.method == 'POST':
        def to_int(val):
            val = (val or '').strip()
            return int(val) if val.isdigit() else None

        def to_float(val):
            val = (val or '').strip().replace(',', '.')
            try:
                return float(val) if val else None
            except ValueError:
                return None

        name = (request.form.get('name') or '').strip()
        if not name:
            return render_template('add_processor.html', arch=arch)

        proc = Processor(
            name=name,
            brand=(request.form.get('brand') or arch.brand),
            microarchitecture_id=arch.id,
            cores=to_int(request.form.get('cores')),
            threads=to_int(request.form.get('threads')),
            cache_l3=to_int(request.form.get('cache_l3')),
            tdp=to_int(request.form.get('tdp')),
            price=to_int(request.form.get('price')),
            year=to_int(request.form.get('year')),
            base_clock=to_float(request.form.get('base_clock')),
            boost_clock=to_float(request.form.get('boost_clock')),
            has_igpu=bool(request.form.get('has_igpu')),
            note=(request.form.get('note') or '').strip() or None,
        )

        db_sess.add(proc)
        db_sess.commit()
        return redirect(url_for('arch_detail', slug=arch.slug))

    return render_template('add_processor.html', arch=arch)


# страница сравнения процессоров
@app.route('/compare')
def compare():
    db_sess = db_session.create_session()
    archs = (
        db_sess.query(Microarchitecture)
        .order_by(Microarchitecture.brand, Microarchitecture.year)
        .all()
    )
    usecases = db_sess.query(UseCase).order_by(UseCase.name).all()

    a = b = uc = None
    a_slug = request.args.get('a')
    b_slug = request.args.get('b')
    uc_slug = request.args.get('usecase')

    if a_slug:
        a = db_sess.query(Microarchitecture).filter(Microarchitecture.slug == a_slug).first()
    if b_slug:
        b = db_sess.query(Microarchitecture).filter(Microarchitecture.slug == b_slug).first()
    if uc_slug:
        uc = db_sess.query(UseCase).filter(UseCase.slug == uc_slug).first()

    # если выбран сценарий — подбираем лучший процессор в каждой архитектуре
    best_a = _best_processor(a, uc) if a and uc else None
    best_b = _best_processor(b, uc) if b and uc else None

    return render_template(
        'compare.html',
        archs=archs, usecases=usecases,
        a=a, b=b, usecase=uc,
        best_a=best_a, best_b=best_b,
    )


# функция определения лучшего процессора по сценарию (возвращает процессор или None)
def _best_processor(arch, usecase):
    if not arch:
        return None
    db_sess = db_session.create_session()
    best, best_score = None, -1
    for p in arch.processors:
        row = db_sess.execute(
            processors_to_usecases.select().where(
                processors_to_usecases.c.processor_id == p.id,
                processors_to_usecases.c.usecase_id == usecase.id,
            )
        ).first()
        score = row.suitability if row else 0
        if score > best_score:
            best, best_score = p, score
    return best


# страница квиза
@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    if request.method == 'POST':
        answers = {
            'task': request.form.get('task'),
            'budget': request.form.get('budget'),
            'priority': request.form.get('priority'),
            'brand': request.form.get('brand'),
        }
        result = calculate_recommendation(answers)
        return render_template(
            'quiz.html',
            questions=QUESTIONS,
            result=result,
            answers=answers,
        )
    return render_template('quiz.html', questions=QUESTIONS, result=None, answers={})


# страница глоссария
@app.route('/glossary')
def glossary():
    db_sess = db_session.create_session()
    terms = db_sess.query(GlossaryTerm).order_by(
        GlossaryTerm.category, GlossaryTerm.sort_order
    ).all()
    # группировка по категориям
    grouped = {}
    for t in terms:
        grouped.setdefault(t.category or 'Прочее', []).append(t)
    return render_template('glossary.html', grouped=grouped)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
