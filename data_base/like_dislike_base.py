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

    'танцы шманцы обниманцы': {'like': 0, 'dislike': 0}
}

# функция, которая сначала убирает из таблицы кодовые слова, которые еще не оценили(и like и dislike == 0)
def not_null_value_dict(dictionary):
    dictionary_without_empty_value = {}
    for i in dictionary:
        if dictionary[i]['like'] == 0 and dictionary[i]['dislike'] == 0:
            continue
        else:
            dictionary_without_empty_value[i] = dictionary[i]
# потом преобразует эту таблицу в более читаемый вид
    pretty_table = ''
    for key, value in dictionary_without_empty_value.items():
        pretty_table += key + '\n'
        pretty_table += str(value) + '\n'
    return pretty_table