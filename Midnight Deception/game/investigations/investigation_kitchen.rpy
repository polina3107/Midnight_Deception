label investigation_kitchen:

    scene kitchen with fade

    menu:
        'Дослідити кухню.':
            jump kitchen_explore

        'Поговорити з Софі.':
            jump kitchen_sophie

        'Повернутися назад.':
            jump investigation

label kitchen_explore:

    call screen kitchen_exploration

    jump investigation_kitchen

screen kitchen_exploration():

    add 'images/bg/kitchen.png' at truecenter

    button:
        xfill True
        yfill True
        action Call('examine_object', place='kitchen_explore', title=None, description='Тут немає нічого цікавого.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/kitchen/kettle.png'
        hover 'images/investigation/kitchen/kettle-hover.png'
        focus_mask True
        action Call('add_evidence', place='kitchen_explore', item='kettle', notification_title='Чайник.', notification_text='Він холодний, хоча Софі казала, що пила чай. Я це запам\'ятаю.')

    textbutton 'Повернутися':
        action Jump('investigation_kitchen')

label kitchen_sophie:

    show sophie normal with fade

    jump kitchen_talk_sophie

label kitchen_talk_sophie:
    menu:
        'Як ти?':
            sophie 'Я?.. Нормально.'
            sophie 'Наскільки це взагалі можливо після того, що сталося.'
            sophie 'Я просто досі не можу повірити, що Даніель...'
            sophie sad 'Він був хорошою людиною.'
            sophie 'Я знала його давно. Між нами було... більше, ніж просто дружба.'
            sophie 'Я його кохала.'
            sophie 'І тепер його більше немає...'
            call add_evidence(place='kitchen_sophie', item='sophie-words-sophie', notification_title='Софі любила Даніеля.', notification_text='Я думаю, варто це запам\'ятати.')
            
        'Як довго ти була на кухні?':
            sophie 'Досить довго.'
            sophie 'Я прийшла сюди ще до вечері.'
            sophie 'Потім залишилася тут, бо хотіла трохи побути сама.'
            sophie 'Не знаю точно, скільки часу минуло.'
            sophie 'Я не чула, що відбувалося в інших кімнатах.'

        'Чи знаєш ти, з ким які стосунки були у Даніеля?':
            sophie 'Ти справді думаєш, що я знаю все про його стосунки з іншими?'
            sophie 'Даніель не розповідав мені багато особистого.'
            sophie 'Але... є дещо.'
            sophie 'Віктор.'
            sophie 'Він завжди заздрив Даніелю.'
            sophie 'Я ніколи не розуміла чому.'
            sophie 'Він намагався це приховувати, але це було помітно.'
            sophie 'Особливо коли Даніель говорив про свої успіхи.'
            sophie 'Мені завжди здавалося дивним, наскільки сильно Віктор йому заздрив.'
            $ sophie_words_victor = True
            $ renpy.notify('Варто поговорити з Віктором щодо цього.')
            call add_evidence(item='sophie-words-victor', place='kitchen_sophie', notification_title='Саме Віктор заздрив?.', notification_text='Це дивно.')

        '(Повернутися назад)':
            hide sophie with fade
            jump investigation_kitchen

    jump kitchen_sophie