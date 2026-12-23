label investigation_living:

    scene living_room
    show miles normal at left4, victor_size
    with fade

    jump living_explore

label living_explore:

    show miles normal at left4, victor_size
    call screen living_exploration

    jump investigation_living

screen living_exploration():

    button:
        xfill True
        yfill True
        action Call('examine_object', place='living_explore', title=None, description='Тут немає нічого цікавого.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/living_room/lighter.png'
        hover 'images/investigation/living_room/lighter-hover.png'
        focus_mask True
        action Call('add_evidence', place='living_explore', item='lighter', notification_title='Запальничка.', notification_text='Здається це Майлза.')

    imagebutton at truecenter:
        idle 'images/investigation/living_room/cards.png'
        hover 'images/investigation/living_room/cards-hover.png'
        focus_mask True
        action Call('examine_object', place='living_explore', title='Карти.', description='Хочеш зіграти?', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/living_room/cup.png'
        hover 'images/investigation/living_room/cup-hover.png'
        focus_mask True
        action Call('examine_object', place='living_explore', title='Чашка.', description='Холодна і пуста.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/living_room/book.png'
        hover 'images/investigation/living_room/book-hover.png'
        focus_mask True
        action Call('examine_object', place='living_explore', title='Книга.', description='Тут нічого цікавого.', hint=None)

    imagebutton:
        at [left4, victor_size]
        idle Transform("miles normal", alpha=0.0)
        hover sprite_glow("miles angry")
        focus_mask "miles angry"
        action Jump('living_miles')

    textbutton 'Повернутися' style "explore_back_button":
        action Jump('investigation')

label living_miles:

    show miles angry at left4, victor_size

    jump living_talk_miles

label living_talk_miles:
    menu:
        'Чому ти такий спокійний?':
            show miles normal at center, victor_size
            with fast_fade
            miles 'А чому я маю панікувати?'
            miles 'Даніель мертвий. Це жахливо, звісно.'
            miles 'Але це нічого не змінить.'
            miles disgust 'Хоча знаєш, що мені здається дивним?'
            miles 'Ти.'
            miles 'Ти занадто багато питаєш.'
            miles 'Постійно ходиш навколо, щось шукаєш, когось підозрюєш...'
            miles 'Може, тобі варто подивитися на себе?'
            call add_evidence(place='living_miles', item='miles-words', notification_title='Його звинувачення в мою сторону звучать надто впевнено.', notification_text='Чому він винуватить саме мене?')

        'Що ти плануєш робити?':
            show miles normal at center, victor_size
            with fast_fade
            miles 'Чекати.'
            miles 'Поліція все одно приїде.'
            miles 'А поки я не бачу сенсу метушитися.'
            miles 'Ти ж не збираєшся самостійно розкривати вбивство?'

        'Що ти думаєш про всіх тут?':
            show miles normal at center, victor_size
            with fast_fade
            miles 'Про всіх?'
            miles 'Ну... більшість із них саме такі, якими здаються.'
            miles angry 'Але Софі...'
            miles 'Вона не така вже й пухнаста, як усі думають.'
            miles 'Уміє посміхатися, коли треба.'
            miles 'І дуже добре приховує те, що насправді думає.'
            miles 'Я б не поспішав їй довіряти.'
            $ renpy.notify('Можливо варто щось пошукати по Софі.')
            $ miles_words_sophie = True

        '(Повернутися назад)':
            jump living_explore

    jump living_miles