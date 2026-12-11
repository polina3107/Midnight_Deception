label investigation_balcony:

    scene balcony with fade

    menu:
        'Дослідити балкон.':
            jump balcony_explore

        'Поговорити з Віктором.':
            jump balcony_victor

        'Повернутися назад.':
            jump investigation

label balcony_explore:

    call screen balcony_exploration

    jump investigation_balcony

screen balcony_exploration():

    add 'images/bg/balcony.png' at truecenter

    button:
        xfill True
        yfill True
        action Call('examine_object', place='balcony_explore', title=None, description='Тут немає нічого цікавого.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/balcony/blood.png'
        hover 'images/investigation/balcony/blood-hover.png'
        focus_mask True
        action Call('add_evidence', place='balcony_explore', item='blood', notification_title='Кров?', notification_text='Саме на балконі, де був Віктор? Я це запам\'ятаю.')

    textbutton 'Повернутися':
        action Jump('investigation_balcony')

label balcony_victor:

    show victor normal with fade

    jump balcony_talk_victor

label balcony_talk_victor:
    menu:
        'Розкажи про ту фігуру, що ти бачив.':
            victor 'Було темно, тому я не зміг роздивитися обличчя.'
            victor 'Але...'
            victor 'Здається, це була Енн.'
            victor 'Хоча я не впевнений.'
            victor 'Дощ, темрява... я міг помилитися.'
            call add_evidence(place='balcony_victor', item='victor-words-enn', notification_title='Тінь схожа на Енн.', notification_text='Це знання має щось важити.')

        'Що ти робив на балконі під час дощу?':
            victor 'Просто стояв.'
            victor 'Мені потрібно було трохи провітрити голову.'
            victor 'Після того, що сталося, я не хотів сидіти серед усіх.'
            victor 'Дощ мене не турбує.'

        'Тобі не холодно тут?':
            victor 'Ні.'
            victor 'Я звик.'

        'Чому ти заздрив Даніелю?' if sophie_words_victor == True:
            victor 'Що?..'
            victor 'Хто тобі це сказав?'
            victor 'Це не твоя справа.'
            victor disgust 'Ти взагалі не знаєш, про що говориш!'
            victor 'Даніель завжди отримував усе, що хотів.'
            victor 'Гроші, повагу, людей навколо себе...'
            victor 'А тепер ти прийшла сюди й вирішила мене допитувати?!'
            'Віктор різко замовк.'
            'Його погляд зупинився на столі поруч.'
            'Він схопив ніж.'
            call add_evidence(place='balcony_victor', item='knife', notification_title='Ніж.', notification_text='Це точно не просто так.')

        '(Повернутися назад)':
            hide victor with fade
            jump investigation_balcony

    jump balcony_victor