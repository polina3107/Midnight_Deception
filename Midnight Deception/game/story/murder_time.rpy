#region murder_time
label murder_time:

    $ can_skip = False
    $ _skipping = False

    scene guest_room
    with fade

    '''
    Даніель дивний сьогодні.

    Але скажу неправду, якщо скажу що він не завжди такий.

    Він так швидко отримав статки, зустрів багато знайомих.

    Невже йому не страшно?

    Невже у нього дійсно такі гарні стосунки зі всіма і він ладен віддати усім хоча б щось.

    Це якось дуже щедро.

    Але після такого вечора мені точно не завадить трохи відпочити.

    Завтра розберуся з усім іншим.

    ...

    '''

    stop music fadeout 1

    play sound "audio/loud.mp3"

    scene guest_room with vpunch

    '''
    Що?

    Що це було?

    '''

    $ renpy.notify('Твій характер впливає на твої рішення.')

    if ch_phlegmatic > ch_choleric:
        $ renpy.notify('Шлях Флегматика')
        '''
        Треба перевірити.

        Якщо це щось серйозне, краще не гаяти час.

        '''
        jump go_to_office

    if ch_choleric > ch_phlegmatic:
        $ renpy.notify('Шлях Холерика')
        '''
        Мені це не подобається.

        І саме тому я не збираюся з'ясовувати, що там сталося.

        '''
        jump escape_minigame
#endregion 

#region mini-game "Escape"
label escape_minigame:

    scene hall with fade

    $ can_skip = False
    $ _skipping = False

    play music "audio/mg_escape_music.mp3"

    $ escape_active = True
    $ escape_hits = 0
    $ escape_time_left = 20.0
    $ escape_target = 10

    $ escape_flash = 0
    $ escape_feedback = ""
    $ escape_mistakes = 0

    call screen escape_intro

    show screen escape_game
    show screen escape_input

    while True:

        $ escape_current_key = generate_escape_key()
        $ escape_key_time_left = 1.0
        $ result = renpy.call_screen("escape_game")

        if result == True:

            play sound "audio/hit.wav"

            $ escape_hits += 1
            $ escape_feedback = "ДОБРЕ"
            $ escape_flash += 1

            if escape_hits >= escape_target:

                $ escape_active = False
                hide screen escape_game
                hide screen escape_input
                jump escape_win

        elif result == False:

            play sound "audio/error.wav"

            $ escape_feedback = "НЕ ТУДИ"
            $ escape_flash += 1

            $ escape_mistakes += 1

            if escape_mistakes >= escape_max_mistakes:

                $ escape_active = False

                hide screen escape_game
                hide screen escape_input

                jump go_to_office

        elif result == "next":
            pass

        elif result == "timeout":

            $ escape_active = False
            hide screen escape_game
            hide screen escape_input

            if escape_hits >= escape_target:
                'Чи я дійсно хочу втекти?'

                'Чи не виглядатиму я ще дивніше, якщо просто зараз втечу?'

                menu:
                    'Тікати':
                        jump escape_win

                    'Залишитися в будинку':
                        '''
                        Краще залишитися тут.

                        Інакше я тільки викликаю непотрібні підозри.

                        Краще мені швидше піти до всіх, поки мене не побачили.
                        '''

                        jump go_to_office
            else:
                '''
                Чорт...

                Не відчиняється.

                Краще мені швидше піти до всіх, поки мене не побачили.
                '''
                
                jump go_to_office
#endregion 

#region ending 1
label escape_win:
    stop music fadeout 1

    play music main_theme

    'Ще трохи...'

    'Давай...'

    play sound "audio/door.mp3"

    scene house with fade

    '''
    Вийшло.

    Я справді це зробила.
    '''

    scene police with fade

    play music ending

    nar 'Поліція затримала підозрюваного у вбивстві Даніеля.'

    nar 'Але чомусь ця новина не приносить полегшення.'

    nar 'Чи правильну людину вони затримали?'

    $ persistent.ending1 = True

    window hide

    scene black
    with fade

    pause 3.0

    return
#endregion 

#region jump go_to_office
label go_to_office:

    $ can_skip = True
    $ _skipping = True

    scene daniel_office_body with fade

    'Даніель...'

    'Він мертвий.'

    show sophie scared at left3
    show ann shocked at right3
    show victor scared at left4
    show miles scared at right4

    sophie 'Я не знаю, що сталося!'

    sophie 'Я просто почула звук і прийшла сюди.'

    miles 'А потім виявила його першою?'

    sophie 'Я вже сказала, що не знаю!'

    ann disgust 'Досить.'

    ann 'Зараз ми лише допомагаємо тому, хто це зробив.'

    victor 'Треба заспокоїтися.'

    if ch_phlegmatic > ch_choleric:
        $ renpy.notify('Шлях Флегматика')
        
        player 'Ніхто зараз не знає, що сталося.'

        player 'Якщо почнемо звинувачувати одне одного, тільки втратимо час.'

        sophie 'Дякую.'

        victor 'Нарешті хтось говорить розумно.'

        ann 'Спокій теж багато про що говорить.'

        miles 'Чудово. Тоді просто посидимо й чекатимемо, поки вбивця сам зізнається?'

        player 'Ні.'

        player 'Але спочатку треба зрозуміти, що ми взагалі знаємо.'

    if ch_choleric > ch_phlegmatic:
        $ renpy.notify('Шлях Холерика')
        $ can_skip = False
        $ _skipping = False

        #region to know extra info

        player 'Досить.'

        player 'Один із вас убив Даніеля.'

        sophie 'Що?!'

        victor 'Не варто зараз…'

        player 'Саме зараз і варто.'

        player 'Поки всі пам\'ятають, що робили до крику.'

        miles 'А ти вже вирішила, що хтось із нас винен?'

        player 'А хіба це не очевидно?'

        ann 'Обережніше.'

        ann 'Зараз ти сама виглядаєш не менш підозріло.'

        player 'Мені байдуже.'

        player 'Я хочу почути, де був кожен.'

        player 'По черзі.'

        player 'Де кожен із вас був перед криком?'

        sophie 'Я була на кухні.'

        sophie 'Готувала чай. Хотіла трохи заспокоїтися після вечері.'

        player 'Ти була сама?'

        sophie 'Так.'

        player 'І що почула?'

        sophie 'Спочатку якийсь звук.'

        sophie 'А потім пішла до кабінету.'

        ann 'Я спочатку заходила до Даніеля...'

        ann 'Ми випили і все.'

        ann 'Після цього я пішла до своєї гостьової кімнати.'

        player 'Що ти там робила?'

        ann 'Читала.'

        player 'Просто читала?'

        ann 'А ти очікувала знайти мене там із ножем?'

        player 'Я просто питаю.'
        
        ann 'Тоді відповідь - так. Я була сама.'

        victor 'Я був на балконі.'

        player 'Ти щось чув?'

        victor 'Крик.'

        victor 'І ще бачив тінь.'

        player 'Чию?'

        victor 'Не знаю.'

        victor 'Вона пройшла в бік кабінету.'

        player 'Ти впевнений?'

        victor 'Ні.'

        victor 'Саме тому й кажу, що це була лише тінь.'

        player 'А ти?'

        miles 'У вітальні.'

        player 'Сам?'

        miles 'Так.'

        player 'І більше нічого?'

        miles 'Ні.'

        player 'Звучить дуже зручно.'

        miles 'А твоя історія звучить краще?'

        player 'Перед криком я була у своїй гостьовій кімнаті.'

        ann 'Цікаво.'
        #endregion
        $ can_skip = True
        $ _skipping = True

    victor 'Усі щось приховують. Це ще не означає, що хтось із нас убив Даніеля.'

    player 'Усі щось приховують.'

    player 'Але хтось із них поводиться дивніше за інших...'

    jump investigation
#endregion  

default escape_current_key = ""
default escape_active = False

default escape_x = 0.5
default escape_y = 0.5

default escape_time_left = 20.0
default escape_hits = 0
default escape_target = 10

default escape_flash = 0
default escape_feedback = ""

default escape_key_time_left = 1.0

default escape_mistakes = 0
default escape_max_mistakes = 3

init python:
    import random
    import string


    def handle_escape_input(key):
        return key == escape_current_key.lower()


    def generate_escape_key():
        global escape_x
        global escape_y

        key = random.choice(string.ascii_uppercase)

        escape_x = random.uniform(0.1, 0.9)
        escape_y = random.uniform(0.1, 0.9)

        return key

screen escape_intro():
    modal True

    timer 5.0 action Return()

    frame:

        xalign 0.5
        yalign 0.5

        background "#000000cc"

        padding (50, 40)

        vbox:

            spacing 25

            text "Escape":
                size 50
                color "#fff"
                xalign 0.5

            text "Press the correct keys in time to escape the mansion before someone notices you.":
                size 28
                color "#ddd"

                text_align 0.5
                xalign 0.5

            text "The sequence will begin shortly...":
                size 24
                color "#999"

                xalign 0.5


screen escape_game():

    if escape_active:

        fixed at screen_shake:

            add Solid("#00000088")

            text escape_current_key at key_pop:
                size 120
                xalign escape_x
                yalign escape_y
                color "#ffffff"
                outlines [(4, "#000000")]

            frame:
                xpos 30
                ypos 30
                background "#00000088"
                padding (15, 10)

                vbox:
                    spacing 8

                    text "Time: [escape_time_left:.1f]":
                        size 35
                        color "#fff"

                    text "Mistakes: [escape_mistakes]/[escape_max_mistakes]":
                        size 28
                        color "#ff9999"

            if escape_flash > 0:
                text escape_feedback at hit_flash:
                    xpos 0.5
                    ypos 0.3
                    xanchor 0.5
                    size 70
                    if escape_feedback == "ДОБРЕ":
                        color "#7dff7d"
                    else:
                        color "#ff5555"
                    outlines [(3, "#000")]

        timer 0.1 repeat True action SetVariable(
            "escape_time_left",
            max(0, escape_time_left - 0.1)
        )

        if escape_flash > 0:
            timer 0.35 action SetVariable("escape_flash", 0)

        timer 0.1 repeat True action If(
            escape_key_time_left > 0,
            true=SetVariable("escape_key_time_left", max(0, escape_key_time_left - 0.1)),
            false=Return("next")
        )

        if escape_time_left <= 0:
            timer 0.01 action Return("timeout")

screen escape_input():

    for letter in "abcdefghijklmnopqrstuvwxyz":

        key "K_" + letter action Return(handle_escape_input(letter))
