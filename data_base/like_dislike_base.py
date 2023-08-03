

poll = {
    'фото': {'like': 0, 'dislike': 0},

    'опыты': {'like': 0, 'dislike': 0},

    'кухонные лайфхаки': {'like': 0, 'dislike': 0},

    'челендж': {'like': 0, 'dislike': 0},

    'бокал': {'like': 0, 'dislike': 0},

    'фортуна': {'like': 0, 'dislike': 0},

    'тикток': {'like': 0, 'dislike': 0},

    'пирог': {'like': 0, 'dislike': 0},

    'таблица': {'like': 0, 'dislike': 0},

    'этикет': {'like': 0, 'dislike': 0},

    'вопросы': {'like': 0, 'dislike': 0},

    'вопросы для семьи': {'like': 0, 'dislike': 0},

    'тесты': {'like': 0, 'dislike': 0},

    'узелок': {'like': 0, 'dislike': 0},

    'игры': {'like': 0, 'dislike': 0},

    'соты': {'like': 0, 'dislike': 0},

    '20 вопросов': {'like': 0, 'dislike': 0},
}

def func_pretty_table(dictionary: dict):
    pretty_table = ''
    for key, value in dictionary.items():
        pretty_table += key + '\n'
        pretty_table += str(value) + '\n'+'\n'
    return pretty_table