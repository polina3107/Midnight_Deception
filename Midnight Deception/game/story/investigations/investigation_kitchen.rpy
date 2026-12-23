label investigation_kitchen:

    scene kitchen
    show sophie sad at left4, sophie_size
    with fade

    jump kitchen_explore

label kitchen_explore:

    show sophie sad at left4, sophie_size
    call screen kitchen_exploration

    jump investigation_kitchen

screen kitchen_exploration():

    button:
        xfill True
        yfill True
        action Call('examine_object', place='kitchen_explore', title=None, description='Тут немає нічого цікавого.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/kitchen/kettle.png'
        hover 'images/investigation/kitchen/kettle-hover.png'
        focus_mask True
        action Call('add_evidence', place='kitchen_explore', item='kettle', notification_title='Чайник.', notification_text='Він холодний, хоча Софі казала, що пила чай. Я це запам\'ятаю.')

    imagebutton at truecenter:
        idle 'images/investigation/kitchen/cup.png'
        hover 'images/investigation/kitchen/cup-hover.png'
        focus_mask True
        action Call('examine_object', place='kitchen_explore', title='Чашка.', description='Вона пуста і холодна, як моє життя.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/kitchen/knife.png'
        hover 'images/investigation/kitchen/knife-hover.png'
        focus_mask True
        action Call('examine_object', place='kitchen_explore', title='Ніж.', description='Плям крові немає.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/kitchen/cupboard.png'
        hover 'images/investigation/kitchen/cupboard-hover.png'
        focus_mask True
        action Call('examine_object', place='kitchen_explore', title='Шкафчик.', description='Як не шукати, нічого цікавого не знайти.', hint=None)

    imagebutton:
        at [left4, sophie_size]
        idle Transform("sophie sad", alpha=0.0)
        hover sprite_glow("sophie sad str")
        focus_mask "sophie sad str"
        action Jump('kitchen_sophie')

    textbutton 'Повернутися' style "explore_back_button":
        action Jump('investigation')

label kitchen_sophie:

    show sophie sad str at left4, sophie_size

    jump kitchen_talk_sophie

label kitchen_talk_sophie:
    menu:
        'Як ти?':
            show sophie sad str at center, sophie_size
            with fast_fade
            sophie 'Я?.. Нормально.'
            sophie 'Наскільки це взагалі можливо після того, що сталося.'
            sophie sad 'Я просто досі не можу повірити, що Даніель...'
            sophie sad str 'Він був хорошою людиною.'
            sophie 'Я знала його давно. Між нами було... більше, ніж просто дружба.'
            sophie 'Я його кохала.'
            sophie sad 'І тепер його більше немає...'
            call add_evidence(place='kitchen_sophie', item='sophie-words-sophie', notification_title='Софі любила Даніеля.', notification_text='Я думаю, варто це запам\'ятати.')
            
        'Як довго ти була на кухні?':
            show sophie at center, sophie_size
            with fast_fade
            sophie 'Досить довго.'
            sophie 'Я прийшла сюди ще до вечері.'
            sophie 'Потім залишилася тут, бо хотіла трохи побути сама.'
            sophie 'Не знаю точно, скільки часу минуло.'
            sophie sad str 'Я не чула, що відбувалося в інших кімнатах.'

        'Чи знаєш ти, з ким які стосунки були у Даніеля?':
            show sophie sad str at center, sophie_size
            with fast_fade
            sophie sad str 'Ти справді думаєш, що я знаю все про його стосунки з іншими?'
            sophie sad 'Даніель не розповідав мені багато особистого.'
            sophie sad str 'Але... є дещо.'
            sophie 'Віктор.'
            sophie 'Він завжди заздрив Даніелю.'
            sophie 'Я ніколи не розуміла чому.'
            sophie 'Він намагався це приховувати, але це було помітно.'
            sophie 'Особливо коли Даніель говорив про свої успіхи.'
            sophie 'Мені завжди здавалося дивним, наскільки сильно Віктор йому заздрив.'
            $ sophie_words_victor = True
            $ renpy.notify('Варто поговорити з Віктором щодо цього.')
            call add_evidence(item='sophie-words-victor', place='kitchen_sophie', notification_title='Саме Віктор заздрив?', notification_text='Це дивно.')

        '(Повернутися назад)':
            jump kitchen_explore

    jump kitchen_sophie