label investigation_living:

    scene living_room with fade

    menu:
        'Дослідити вітальню.':
            jump living_explore

        'Поговорити з Майлзом.':
            jump living_miles

        'Повернутися назад.':
            jump investigation

label living_explore:

    call screen living_exploration

    jump investigation_living

screen living_exploration():

    add 'images/bg/living_room.png' at truecenter

    button:
        xfill True
        yfill True
        action Call('examine_object', place='living_explore', title=None, description='Тут немає нічого цікавого.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/living_room/lighter.png'
        hover 'images/investigation/living_room/lighter-hover.png'
        focus_mask True
        action Call('add_evidence', place='living_explore', item='lighter', notification_title='Запальничка.', notification_text='Здається це Майлза.')

    textbutton 'Повернутися':
        action Jump('investigation_living')

label living_miles:

    show miles normal with fade

    jump living_talk_miles

label living_talk_miles:
    menu:
        'Чому ти такий спокійний?':
            miles 'А чому я маю панікувати?'
            miles 'Даніель мертвий. Це жахливо, звісно.'
            miles 'Але це нічого не змінить.'
            miles 'Хоча знаєш, що мені здається дивним?'
            miles 'Ти.'
            miles 'Ти занадто багато питаєш.'
            miles 'Постійно ходиш навколо, щось шукаєш, когось підозрюєш...'
            miles 'Може, тобі варто подивитися на себе?'
            call add_evidence(place='living_miles', item='miles-words', notification_title='Його звинувачення в мою сторону звучать надто впевнено.', notification_text='Чому він винуватить саме мене?')

        'Що ти плануєш робити?':
            miles 'Чекати.'
            miles 'Поліція все одно приїде.'
            miles 'А поки я не бачу сенсу метушитися.'
            miles 'Ти ж не збираєшся самостійно розкривати вбивство?'

        'Що ти думаєш про всіх тут?':
            miles 'Про всіх?'
            miles 'Ну... більшість із них саме такі, якими здаються.'
            miles 'Але Софі...'
            miles 'Вона не така вже й пухнаста, як усі думають.'
            miles 'Уміє посміхатися, коли треба.'
            miles 'І дуже добре приховує те, що насправді думає.'
            miles 'Я б не поспішав їй довіряти.'
            $ renpy.notify('Можливо варто щось пошукати по Софі.')
            $ miles_words_sophie = True

        '(Повернутися назад)':
            hide miles with fade
            jump investigation_living

    jump living_miles