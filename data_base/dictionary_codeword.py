from aiogram.types import FSInputFile


LINKS_CODEWORD_DICT = {
    'фото': 'https://pin.it/59zwHYL',
    'опыты': 'https://bit.ly/2WHFQBS',
    'кухонные лайфхаки': 'https://www.canva.com/design/DAEzSc4tOrA/Qsr5tIgi5-skjU06A8pEsA/watch?utm_content=DAEzSc4tOrA&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink',
    'танцы шманцы обниманцы': 'https://yandex.ru/video/preview/3611247226451564714',

}

VIDEO_CODEWORD_DICT = {
    'челендж': FSInputFile(path='material/video/Челендж.mp4'),
    'бокал': FSInputFile(path='material/video/Бокал.mp4'),
    'фортуна': FSInputFile(path='material/video/Фортуна.mp4'),
    'тикток': FSInputFile(path='material/video/Тикток.mp4')
}

PICTURE_CODEWORD_DICT = {
    'пирог': FSInputFile(path='material/pictures/Пирог.png'),
    'таблица': FSInputFile(path='material/pictures/Таблица.png')
}

FILE_CODEWORD_DICT = {
    'этикет': FSInputFile(path='material/files/Этикет.pdf'),
    'вопросы': FSInputFile(path='material/files/Вопросы.pdf'),
    'вопросы для семьи': FSInputFile(path='material/files/Вопросы для семьи.pdf'),
    'тесты': FSInputFile(path='material/files/Тесты.pdf'),
    'узелок': FSInputFile(path='material/files/Узелок.pdf'),
    'игры': FSInputFile(path='material/files/Игры.pdf'),
    'соты': FSInputFile(path='material/files/Соты.pdf'),
    '20 вопросов': FSInputFile(path='material/files/20 вопросов.pdf'),
}
WITHOUT_VOTE_WORD_DICT = {
    'бантик': FSInputFile(path='material/video/Бантик.MP4'),
    'скидка': 'Спасибо за ваш заказ! 🫶🏻\n\n'
              'Для вас мы приготовили промокод «хочуеще», который даст скидку 15% на любой заказ. Промокод действует на нашем сайте letstrystore.ru\n\n'
              '⭐️⭐️⭐️⭐️⭐️\n'
              'Будем очень благодарны, если вы оставите нам отзыв на маркетплейсах: это поможет другим узнать о нашем магазине!'
}
