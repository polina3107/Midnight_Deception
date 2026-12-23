label investigation_office:

    scene daniel_office
    show ann normal 2 at left4, ann_size
    with fade

    jump office_explore

label office_explore:

    show ann normal 2 at left4, ann_size
    call screen office_exploration

    jump investigation_office

screen office_exploration():

    button:
        xfill True
        yfill True
        action Call('examine_object', place='office_explore', title=None, description='Тут немає нічого цікавого.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/letter.png'
        hover 'images/investigation/daniel_office/letter-hover.png'
        focus_mask True
        if ann_words_sophie == True and miles_words_sophie == True:
            action Call('add_evidence', place='office_explore', item='letter', notification_title='Варто пошукати у книзі листи.', notification_text='Тут лист Софі. Вона пише, що ненавидить дружину Даніеля, бо кохала його.')
        else:
            action Call('examine_object', place='office_explore', title='Книга.', description='Просто книга.', hint='Нащо вона мені потрібна?')

    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/amulet.png'
        hover 'images/investigation/daniel_office/amulet-hover.png'
        focus_mask True
        if ann_words_ann == True:
            action Call('add_evidence', place='office_explore', item='amulet', notification_title='Я заглядаю у шафу.', notification_text='Тут лежить амулет Енн.')
        else:
            action Call('examine_object', place='office_explore', title='Шафа відкрита.', description='Там щось лежить.', hint='Але чи варто мені копатися в особистих речах Даніеля?')
            
    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/scarf.png'
        hover 'images/investigation/daniel_office/scarf-hover.png'
        focus_mask True
        action Call('add_evidence', place='office_explore', item='scarf', notification_title='Шарф, схожий на той, що носила Енн.', notification_text='Я думаю, варто це запам\'ятати.')
        
    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/bookcase.png'
        hover 'images/investigation/daniel_office/bookcase-hover.png'
        focus_mask True
        action Call('examine_object', place='office_explore', title='Книжкова шафа.', description='Дуже велика, але нічого важливого тут нема.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/books.png'
        hover 'images/investigation/daniel_office/books-hover.png'
        focus_mask True
        action Call('examine_object', place='office_explore', title='Книжки.', description='Тут їх дуже багато...', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/currentbook.png'
        hover 'images/investigation/daniel_office/currentbook-hover.png'
        focus_mask True
        action Call('examine_object', place='office_explore', title='Книга з обкладинкою Даніеля.', description='Він більше ніколи її не дочитає...', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/letterwork.png'
        hover 'images/investigation/daniel_office/letterwork-hover.png'
        focus_mask True
        action Call('examine_object', place='office_explore', title='Багато листів від партнерів.', description='Вони вже не дочекаються відповіді.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/morebooks.png'
        hover 'images/investigation/daniel_office/morebooks-hover.png'
        focus_mask True
        action Call('examine_object', place='office_explore', title='Книги, книги, і ще раз книги.', description='Їх тут бескінечність.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/papers.png'
        hover 'images/investigation/daniel_office/papers-hover.png'
        focus_mask True
        action Call('examine_object', place='office_explore', title='Купа паперів по роботі.', description='Зараз вони вже нічого не вартують.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/photo.png'
        hover 'images/investigation/daniel_office/photo-hover.png'
        focus_mask True
        action Call('examine_object', place='office_explore', title='Фотографія.', description='На ній зображена дружина Даніеля.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/table.png'
        hover 'images/investigation/daniel_office/table-hover.png'
        focus_mask True
        action Call('examine_object', place='office_explore', title='Стіл Даніеля.', description='Тут немає нічого цінного для розслідування.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/water.png'
        hover 'images/investigation/daniel_office/water-hover.png'
        focus_mask True
        action Call('examine_object', place='office_explore', title='Стакан води.', description='Дійсно думаєш це якось допоможе розслідуванню?', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/window.png'
        hover 'images/investigation/daniel_office/window-hover.png'
        focus_mask True
        action Call('examine_object', place='office_explore', title='Вікно.', description='Дощ вже давно іде.', hint=None)

    imagebutton at truecenter:
        idle 'images/investigation/daniel_office/work.png'
        hover 'images/investigation/daniel_office/work-hover.png'
        focus_mask True
        action Call('examine_object', place='office_explore', title='Щось по роботі Даніеля.', description='Це нам точно не допоможе.', hint=None)

    imagebutton:
        at [left4, ann_size]
        idle "ann normal 2"
        hover sprite_glow("ann disgust 2")
        focus_mask "ann disgust 2"
        action Jump('office_ann')

    textbutton 'Повернутися' style "explore_back_button":
        action Jump('investigation')

label office_ann:

    show ann disgust 2 at left4, ann_size

    jump office_talk_ann

label office_talk_ann:
    menu:
        'Що ти думаєш про все, що сталося?':
            show ann disgust 2 at center, ann_size
            with fast_fade
            ann'Я досі не можу повірити, що це сталося.'
            ann 'Ще кілька годин тому ми всі сиділи за одним столом.'
            ann 'А тепер кожен дивиться на іншого й думає, хто міг це зробити.'
            ann normal 2 'Я лише сподіваюся, що ми знайдемо правильну відповідь.'

        'Що ти знаєш про Даніеля?':
            show ann normal 2 at center, ann_size
            with fast_fade
            ann 'Даніель не довіряв людям.'
            ann 'Особливо коли йшлося про важливі речі.'
            ann 'Він ховав свої листи в книжках. Деякі з них я бачила особисто.'
            ann 'Якщо шукаєш щось, що могло б пояснити його смерть — перевір його книги.'
            $ renpy.notify('Можливо варто перевірити книжки краще?')
            $ ann_words_sophie = True

        'Що ти робила в кабінеті Даніеля?':
            show ann angry 2 at center, ann_size
            with fast_fade
            ann 'Ми розмовляли. Нічого більше.'
            ann 'Я пішла звідти ще до того, як почалася вся ця метушня.'
            ann 'Тільки... здається, я там загубила свій амулет.'
            ann 'Я шукала його, але не знайшла.'
            $ renpy.notify('Варто пошукати амулет Енн в кабінеті...')
            $ ann_words_ann = True

        '(Повернутися назад)':
            jump office_explore

    jump office_ann