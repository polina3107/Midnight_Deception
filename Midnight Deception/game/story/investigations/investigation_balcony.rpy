label investigation_balcony:

    scene balcony
    show victor normal at left4, victor_size
    with fade

    jump balcony_explore

label balcony_explore:

    show victor normal at left4, victor_size
    call screen balcony_exploration

    jump investigation_balcony

screen balcony_exploration():

    button:
        xfill True
        yfill True
        action Call('examine_object', place='balcony_explore', title=None, description='Тут немає нічого цікавого.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/balcony/blood.png'
        hover 'images/investigation/balcony/blood-hover.png'
        focus_mask True
        action Call('add_evidence', place='balcony_explore', item='blood', notification_title='Кров?', notification_text='Саме на балконі, де був Віктор? Я це запам\'ятаю.')

    imagebutton at truecenter:
        idle 'images/investigation/balcony/towel.png'
        hover 'images/investigation/balcony/towel-hover.png'
        focus_mask True
        action Call('examine_object', place='balcony_explore', title='Рушник.', description='Мабуть це Даніеля.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/balcony/outside.png'
        hover 'images/investigation/balcony/outside-hover.png'
        focus_mask True
        action Call('examine_object', place='balcony_explore', title='Не думаю, що зараз час стрибати з вікна.', description='Треба було тікати раніше.', hint=None)

    imagebutton:
        at [left4, victor_size]
        idle Transform("victor normal", alpha=0.0)
        hover sprite_glow("victor disgust")
        focus_mask "victor disgust"
        action Jump('balcony_victor')

    textbutton 'Повернутися' style "explore_back_button":
        action Jump('investigation')

label balcony_victor:

    show victor disgust at left4, victor_size

    jump balcony_talk_victor

label balcony_talk_victor:
    menu:
        'Розкажи про ту фігуру, що ти бачив.':
            show victor normal at center, victor_size 
            with fast_fade
            victor 'Було темно, тому я не зміг роздивитися обличчя.'
            victor 'Але...'
            victor 'Здається, це була Енн.'
            victor disgust 'Хоча я не впевнений.'
            victor normal 'Дощ, темрява... я міг помилитися.'
            call add_evidence(place='balcony_victor', item='victor-words-enn', notification_title='Тінь схожа на Енн.', notification_text='Це знання має щось важити.')

        'Що ти робив на балконі під час дощу?':
            show victor normal at center, victor_size
            with fast_fade
            victor 'Просто стояв.'
            victor 'Мені потрібно було трохи провітрити голову.'
            victor 'Після того, що сталося, я не хотів сидіти серед усіх.'
            victor 'Дощ мене не турбує.'

        'Тобі не холодно тут?':
            show victor happy at center, victor_size
            with fast_fade
            victor 'Ні.'
            victor 'Я звик.'

        'Чому ти заздрив Даніелю?' if sophie_words_victor == True:
            show victor normal at center, victor_size
            with fast_fade
            victor 'Що?..'
            victor 'Хто тобі це сказав?'
            victor 'Це не твоя справа.'
            victor disgust 'Ти взагалі не знаєш, про що говориш!'
            victor 'Даніель завжди отримував усе, що хотів.'
            victor 'Гроші, повагу, людей навколо себе...'
            'Віктор різко замовк.'
            victor knife 'А тепер ти прийшла сюди й вирішила мене допитувати?!'
            'Ніж...'
            victor disgust 'Вибач...'
            call add_evidence(place='balcony_victor', item='knife', notification_title='Ніж.', notification_text='Це точно не просто так.')

        '(Повернутися назад)':
            jump balcony_explore

    jump balcony_victor