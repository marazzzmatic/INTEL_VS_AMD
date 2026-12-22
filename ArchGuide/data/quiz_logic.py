QUESTIONS = [
    {
        "id": "task",
        "text": "Для какой основной задачи выбираете процессор?",
        "answers": [
            {"id": "gaming",       "text": "Игры в высоком FPS"},
            {"id": "productivity", "text": "Монтаж, 3D, программирование, многозадачность"},
            {"id": "ai",           "text": "Локальные нейросети и ИИ-задачи"},
            {"id": "office",       "text": "Офис, учёба, тихая и экономная сборка"},
        ],
    },
    {
        "id": "budget",
        "text": "Какой бюджет на процессор?",
        "answers": [
            {"id": "budget", "text": "До 20 000 ₽ (базовый уровень)"},
            {"id": "mid",    "text": "20 000 – 40 000 ₽ (оптимальный баланс)"},
            {"id": "high",   "text": "Более 40 000 ₽ (максимум производительности)"},
        ],
    },
    {
        "id": "priority",
        "text": "Что для вас важнее?",
        "answers": [
            {"id": "fps",     "text": "Максимальный FPS и минимальные задержки"},
            {"id": "multi",   "text": "Многопоточная скорость и рендер"},
            {"id": "power",   "text": "Низкое энергопотребление и нагрев"},
            {"id": "upgrade", "text": "Долгосрочная платформа под апгрейд"},
        ],
    },
    {
        "id": "upgrade",
        "text": "Планируете обновляться через 3–4 года?",
        "answers": [
            {"id": "yes", "text": "Да, хочу оставить платформу"},
            {"id": "no", "text": "Нет, беру надолго"},
        ],
    },
]


# возвращает словарь с рекомендациями для Intel и AMD + архитектурным обоснованием
def calculate_recommendation(answers):
    task = answers.get('task') or 'gaming'
    budget = answers.get('budget') or 'mid'
    priority = answers.get('priority') or 'fps'
    upgrade = answers.get('upgrade') or 'no'

    rec = {
        'title': 'Рекомендация для ваших задач',
        'desc': '',
        'intel': {
            'name': 'Intel Core Ultra 7 265K',
            'arch': 'Arrow Lake (Lion Cove + Skymont), LGA 1851',
            'points': [],
            'arch_slug': 'arrow-lake',
        },
        'amd': {
            'name': 'AMD Ryzen 7 7800X3D',
            'arch': 'Zen 4 + 3D V-Cache, AM5',
            'points': [],
            'arch_slug': 'zen-4',
        },
        'reasons': [],
        'usecase': 'gaming',
        'compare_a': 'arrow-lake',
        'compare_b': 'zen-4',
    }

    if task == 'gaming' or priority == 'fps':
        rec['amd']['name'] = 'AMD Ryzen 7 7800X3D / 9800X3D'
        rec['amd']['arch'] = 'Zen 4/5 + 3D V-Cache (96 МБ L3)'
        rec['amd']['arch_slug'] = 'zen-4'
        rec['amd']['points'] = [
            '<strong>Микроархитектура:</strong> 3D V-Cache (96 МБ L3) резко снижает промахи кэша',
            '<strong>Почему для игр:</strong> минимальные задержки и высокий 1% low FPS',
            '<strong>Платформа:</strong> AM5 с долгосрочной поддержкой апгрейда',
        ]

        rec['intel']['name'] = 'Intel Core Ultra 7 265K / i5-13600K'
        rec['intel']['arch'] = 'Arrow Lake / Raptor Lake (P+E ядра)'
        rec['intel']['arch_slug'] = 'arrow-lake'
        rec['intel']['points'] = [
            '<strong>Микроархитектура:</strong> гибридные P+E ядра и высокий IPC',
            '<strong>Почему для игр:</strong> высокая частота буста, а E-ядра забирают фон (стрим, Discord)',
            '<strong>Особенность:</strong> в чистых играх уступает 3D V-Cache, но сильнее в многозадачности',
        ]

        rec['desc'] = (
            'В играх ключевую роль играют кэш L3 и задержки доступа к памяти. '
            'AMD с 3D V-Cache даёт самый ровный фреймтайм, а Intel с высоким IPC '
            'и гибридными ядрами отлично держит фоновые задачи.'
        )
        rec['reasons'] = [
            'Большой кэш L3 у AMD сокращает обращения к медленной RAM и просадки FPS',
            'У Intel E-ядра разгружают P-ядра, когда параллельно работают браузер, запись и мессенджеры',
            'Если в приоритете апгрейд платформы — AM5 даёт длинную жизненную линию, LGA 1851 — новую тайловую платформу',
        ]
        rec['usecase'] = 'gaming'
        rec['compare_a'] = 'arrow-lake'
        rec['compare_b'] = 'zen-4'

    elif task == 'productivity' or priority == 'multi':
        rec['intel']['name'] = 'Intel Core Ultra 9 285K / i9-14900K'
        rec['intel']['arch'] = 'Arrow Lake / Raptor Lake Refresh (24 ядра)'
        rec['intel']['arch_slug'] = 'arrow-lake'
        rec['intel']['points'] = [
            '<strong>Микроархитектура:</strong> 8 P-ядер + 16 E-ядер дают до 32 потоков',
            '<strong>Почему для рендера:</strong> максимальная многопоточная пропускная способность',
            '<strong>Особенность:</strong> E-ядра эффективно закрывают фоновые компиляции и экспорт',
        ]

        rec['amd']['name'] = 'AMD Ryzen 9 9950X / 7950X'
        rec['amd']['arch'] = 'Zen 5 / Zen 4 (2 × CCD + IOD, 16 ядер / 32 потока)'
        rec['amd']['arch_slug'] = 'zen-5'
        rec['amd']['points'] = [
            '<strong>Микроархитектура:</strong> 16 полноценных ядер Zen и чиплетная компоновка CCD+IOD',
            '<strong>Почему для рендера:</strong> высокая предсказуемая производительность на ядро и AVX-512',
            '<strong>Особенность:</strong> отлично масштабируется в 3D-моделировании и научных расчётах',
        ]

        rec['desc'] = (
            'В многопоточных задачах решают число потоков, IPC и пропускная способность '
            'подсистемы памяти. Intel берёт числом E-ядер, а AMD — 16 полноценными ядрами Zen '
            'и поддержкой AVX-512.'
        )
        rec['reasons'] = [
            'Большее число потоков напрямую ускоряет рендер, компиляцию и экспорт видео',
            'Чиплеты CCD у AMD упрощают масштабирование ядер без огромного монолитного кристалла',
            'Гибридные E-ядра Intel освобождают P-ядра от фоновых задач',
        ]
        rec['usecase'] = 'rendering'
        rec['compare_a'] = 'arrow-lake'
        rec['compare_b'] = 'zen-5'

    elif task == 'ai':
        rec['intel']['name'] = 'Intel Core Ultra 9 285K / 7 265K (с NPU)'
        rec['intel']['arch'] = 'Arrow Lake + встроенный NPU'
        rec['intel']['arch_slug'] = 'arrow-lake'
        rec['intel']['points'] = [
            '<strong>Микроархитектура:</strong> выделенный NPU разгружает CPU и GPU при ИИ-инференсе',
            '<strong>Почему для ИИ:</strong> локальные ассистенты, шумоподавление и обработка видео',
            '<strong>Память:</strong> поддержка быстрой DDR5 ускоряет загрузку весов моделей',
        ]

        rec['amd']['name'] = 'AMD Ryzen 9 9950X / Ryzen 7 9700X'
        rec['amd']['arch'] = 'Zen 5 + полноширинный AVX-512'
        rec['amd']['arch_slug'] = 'zen-5'
        rec['amd']['points'] = [
            '<strong>Микроархитектура:</strong> полноценный AVX-512 и увеличенный FPU',
            '<strong>Почему для ИИ:</strong> высокая векторная производительность на CPU',
            '<strong>Особенность:</strong> 16 ядер / 32 потока для параллельных расчётов',
        ]

        rec['desc'] = (
            'Для локального ИИ важны NPU/векторные блоки и быстрая память. '
            'Intel Core Ultra содержит отдельный NPU, а AMD Zen 5 даёт полноширинный AVX-512 '
            'и высокую CPU-производительность.'
        )
        rec['reasons'] = [
            'NPU у Intel снимает нагрузку с CPU/GPU при работе с лёгкими локальными моделями',
            'AVX-512 у AMD ускоряет матричные и векторные операции',
            'Скорость DDR5 напрямую влияет на загрузку и инференс моделей',
        ]
        rec['usecase'] = 'ai'
        rec['compare_a'] = 'arrow-lake'
        rec['compare_b'] = 'zen-5'

    else:
        rec['intel']['name'] = 'Intel Core Ultra 5 / Core i5'
        rec['intel']['arch'] = 'Гибридная схема P+E, низкий нагрев'
        rec['intel']['arch_slug'] = 'alder-lake'
        rec['intel']['points'] = [
            '<strong>Микроархитектура:</strong> E-ядра экономят энергию в простое и офисе',
            '<strong>Почему для офиса:</strong> тихая работа, низкий TDP и быстрый отклик',
            '<strong>Графика:</strong> встроенного iGPU хватает для мультимедиа и офиса',
        ]

        rec['amd']['name'] = 'AMD Ryzen 5 8600G / Ryzen 7 7700'
        rec['amd']['arch'] = 'Zen 4 / Zen 5 (TSMC, 65 Вт)'
        rec['amd']['arch_slug'] = 'zen-4'
        rec['amd']['points'] = [
            '<strong>Микроархитектура:</strong> тонкий техпроцесс и низкий TDP 65 Вт',
            '<strong>Почему для офиса:</strong> холодный и тихий процессор',
            '<strong>Графика:</strong> встроенное ядро закрывает базовые задачи без дискретной карты',
        ]

        rec['desc'] = (
            'Для офиса и учёбы важны низкий нагрев, тишина и адекватное энергопотребление. '
            'Гибридные E-ядра Intel и экономичный техпроцесс AMD Zen обеспечивают комфортную '
            'повседневную работу.'
        )
        rec['reasons'] = [
            'Низкий TDP позволяет обойтись простым и тихим охлаждением',
            'Встроенная графика закрывает офис, видео и лёгкие задачи',
            'Энергоэффективные ядра снижают расход в простое',
        ]
        rec['usecase'] = 'office'
        rec['compare_a'] = 'alder-lake'
        rec['compare_b'] = 'zen-4'

    if upgrade == 'yes':
        rec['amd']['points'].append(
            '<strong>Ваш выбор:</strong> платформа AM5 с долгосрочной поддержкой сокета удобна для поэтапного апгрейда'
        )
        rec['reasons'].append(
            'Если планируете обновление через 3–4 года, выгоднее платформа с длинным жизненным циклом (AM5) и запасом по охлаждению/питанию'
        )
    else:
        rec['reasons'].append(
            'Если апгрейд не планируется, важнее сразу взять сбалансированный процессор с хорошим IPC, кэшем L3 и умеренным нагревом'
        )

    if budget == 'budget':
        rec['reasons'].append(
            'В бюджетном сегменте разумно смотреть на средние модели с достаточным кэшем L3, а не на флагманы'
        )
    elif budget == 'high':
        rec['reasons'].append(
            'При высоком бюджете раскрываются старшие модели с максимальным кэшем и числом ядер'
        )

    return rec
