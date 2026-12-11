#region arrival
label arrival:
    scene house with fade

    '''
    Схоже, я приїхала якраз вчасно.

    Хмари вже збираються. Дощ буде сильний.

    Потрібно скоріш заходити всередину.
    '''

    scene hall with fade

    show sophie normal at center, sophie_size
    with fade

    unknown 'Добрий вечір.'

    player 'Добрий вечір... Ми знайомі?'

    unknown 'Поки що ні.'

    sophie happy 'Я Софі.'

    sophie sad 'Працювала у Даніеля до того як його дружина…'

    sophie happy 'А тебе як звуть?'

    player '[player].'

    player 'Рада познайомитися.'

    sophie happy 'Взаємно. Ти теж до Даніеля?'

    player 'Так. Він сказав, що хоче познайомити мене зі своїми друзями.'

    sophie happy 'Тоді сьогодні нас таких кілька.'

    show sophie normal at left2, sophie_size
    with move
    
    show ann disgust at right2, ann_size
    with fade   

    unknown 'Друзями?'

    sophie angry 'Не починай.'

    unknown 'Я лише уточнила.'

    player 'А ви?'

    ann normal 'Енн.'

    player 'Приємно познайомитися.'

    ann normal 'Побачимо.'

    'Мій погляд падає в бік коридору.'

    player 'А там хто?'

    sophie normal 'Віктор. Він весь вечір намагається переконати себе, що все гаразд.'

    show victor normal at center, victor_size
    show sophie normal at left3
    show ann disgust at right3

    with move

    victor normal 'О, ще один гість.'

    player 'Схоже, я остання.'

    victor normal 'До речі…'

    victor normal 'якщо підете на балкон – не дивуйтеся, якщо зустрінете Майлза.'

    player 'Він теж гість?'

    victor normal 'Формально.'

    scene corridor with fade

    '''
    Не знаю що саме мною керує.

    Але є бажання познайомитися зі всіма.

    Це може стати в нагоді.
    '''

    scene balcony with fade

    play music rain_thunder

    show miles disgust at center, victor_size 
    with dissolve

    miles 'Ти новенька.'

    player 'А ти, мабуть, Майлз.'

    miles 'Уже встигли попередити?'

    player 'Лише сказали, що ти тут.'

    miles 'Значить, ще не встигли зіпсувати мені репутацію.'

    player 'Не хвилюйся. Я ще ні про кого нічого не думаю.'

    miles ' Ти взагалі завжди так спокійно реагуєш на незнайомих людей?'

    menu:
        'А що, я маю нервувати через кожного нового знайомого?':
            $ renpy.notify('Твої відповіді визначають твій характер.')
            player 'А що, я маю нервувати через кожного нового знайомого?'
            $ ch_phlegmatic += 1

        'А ти завжди так багато говориш, коли хочеш справити враження?':
            $ renpy.notify('Твої відповіді визначають твій характер.')
            player 'А що, я маю нервувати через кожного нового знайомого?'
            $ ch_choleric += 1

    miles 'Цікаво.'

    show miles normal at right2, victor_size

    show daniel normal at left2, victor_size
    with dissolve

    daniel '[player]. Нарешті.'

    player 'Не міг сказати, що запрошуєш половину міста?'

    daniel 'Тоді ти могла б не приїхати.'

    player 'Можливо.'

    daniel 'Ходімо. Покажу тобі дім.'

    menu:
        'Добре. Хочу зрозуміти, що тут взагалі відбувається.':
            $ renpy.notify('Твої відповіді визначають твій характер.')
            player 'Добре. Хочу зрозуміти, що тут взагалі відбувається.'
            $ ch_phlegmatic += 1

        'Нарешті. Я вже почала думати, що тут ніхто не знає, як приймати гостей.':
            $ renpy.notify('Твої відповіді визначають твій характер.')
            player 'Нарешті. Я вже почала думати, що тут ніхто не знає, як приймати гостей.'
            $ ch_choleric += 1

    jump dinner
#endregion

#region dinner
label dinner:
    stop music fadeout 1
    play music main_theme
    
    scene dining_room with fade
    show daniel normal at center, victor_size

    daniel 'Сподіваюся, вечеря вам сподобалася.'

    show sophie happy at right4, sophie_size

    sophie 'Було чудово.'

    show miles normal at left4, victor_size

    miles 'Ти завжди такий скромний?'

    daniel 'Лише коли це доречно.'

    show ann normal at right3, ann_size

    ann normal 'Тоді, мабуть, зараз буде щось важливе.'

    daniel 'Як завжди, Енн, ти все помічаєш.'

    daniel 'Я запросив вас сьогодні не лише заради вечері.'

    daniel 'Ви всі знаєте, що в мене немає дітей, яким я міг би залишити свої статки.'

    daniel quest 'Я міг би обрати когось із вас.'

    daniel normal 'Але я вирішив інакше.'

    miles 'І ось тут починається найцікавіше.'

    daniel 'Саме так.'

    daniel 'Після моєї смерті більша частина моїх статків буде передана на благодійність.'
    
    daniel 'Кожен із вас також отримає певну суму.'

    sophie 'Це дуже щедро.'

    daniel 'Є одна умова.'

    daniel 'Ці гроші можна буде використати лише на благодійність.'

    miles 'Тобто ти вирішив навіть після смерті контролювати, що нам робити з грошима?'

    daniel 'Я б назвав це хорошим стимулом стати кращими людьми.'

    ann 'А якщо я сама вирішу, кому допомогти?'

    daniel 'Це вже буде твій вибір.'

    sophie 'Мені здається, це чудова ідея.'

    show victor normal at left3, victor_size

    victor 'Я теж не бачу в цьому нічого поганого.'

    miles 'Звичайно. Особливо якщо твої гроші й так не забирають.'

    victor disgust 'Я не це мав на увазі.'

    daniel 'Досить.'

    daniel 'Я не збираюся змушувати вас радіти моєму рішенню.'

    daniel 'А ти що скажеш, [player]?'

    menu:
        'А навіщо ти взагалі зібрав нас, якщо вже все вирішив?':

            $ can_skip = True
            $ _skipping = True

            $ renpy.notify('Твої відповіді визначають твій характер.')
            player 'А навіщо ти взагалі зібрав нас, якщо вже все вирішив?'
            $ ch_choleric += 1

            daniel 'Цікаве питання.'

            player 'Можна було просто залишити це в заповіті.'

            miles 'Нарешті хтось сказав це вголос.'

            sophie 'Не думаю, що Даніель хотів когось образити.'

            player 'Я й не ображаюся. Просто хочу зрозуміти, навіщо цей вечір.'

            daniel 'Можливо, скоро зрозумієш.'

        'Якщо це твоє рішення, я не бачу причин його оскаржувати.':

            $ renpy.notify('Твої відповіді визначають твій характер.')
            player 'Якщо це твоє рішення, я не бачу причин його оскаржувати.'
            $ ch_phlegmatic += 1

            daniel 'Розумна відповідь.'

            player 'Але мені цікаво інше. Чому ти вирішив сказати про це саме зараз?'

            daniel 'Бо деякі рішення краще оголошувати особисто.'

            victor 'Думаю, це справедливо.'

            player 'Можливо.'

            daniel 'Приємно бачити, що хоча б хтось не поспішає робити висновки.'

    jump murder_time
#endregion 