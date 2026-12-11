#region after 2 mini-games
label endings(character):

    stop music fadeout 1
    play music main_theme

    scene black
    with fade

    'Я знаю хто винен.'

    if character == 'enn':
        jump ending_ann

    elif character == 'sophie':
        jump ending_sophie

    elif character == 'victor':
        jump ending_victor

    elif character == 'miles' and ch_choleric > ch_phlegmatic:
        jump ending_miles

    elif character == 'miles' and ch_phlegmatic > ch_choleric:
        jump ending_mc

#endregion 

#region ending2
label ending_ann:

    scene daniel_office
    with fade

    show ann disgust

    player 'Енн.'

    ann 'Ти справді думаєш, що це була я?'

    player 'Твій амулет був у кабінеті Даніеля.'

    player 'Там же залишився шарф.'

    player 'А Віктор бачив дивну тінь, схожу на тебе.'

    ann angry 'І це все?'

    player 'Цього достатньо.'

    ann 'Тоді, мабуть, ти вже вирішила все за мене.'

    play music ending

    nar 'Енн забрала поліція.'

    $ persistent.ending2 = True

    call end('daniel_office')
#endregion 

#region ending3
label ending_sophie:

    scene kitchen
    with fade

    show sophie normal

    player 'Софі.'

    sophie scared 'Я не хотіла його смерті.'

    player 'Тоді поясни лист.'

    sophie '...'

    player 'Холодний чайник теж не дуже допомагає твоїй історії.'

    player 'А твої власні слова про Даніеля лише підтвердили решту.'

    sophie 'Ти все одно вже вирішила.'

    player 'Можливо.'

    play music ending

    nar 'Софі забрала поліція.'

    $ persistent.ending3 = True

    call end('kitchen')
#endregion 

#region ending4
label ending_victor:

    scene balcony
    with fade

    show victor scared

    player 'Віктор.'

    victor disgust 'Ти нічого не довела.'

    player 'Ти схопився за ніж, коли я запитала про Даніеля.'

    player 'На балконі залишилася кров.'

    player 'А Софі підтвердила, що у вас були свої причини для конфлікту.'

    victor 'Це не означає, що я його вбив.'

    player 'Але виглядає переконливо.'

    play music ending

    nar 'Віктора забрала поліція.'

    $ persistent.ending4 = True

    call end('balcony')
#endregion 

label end(location):
    scene expression location

    nar 'Усі занадто швидко погодились що це і є вбивця.'

    nar 'Усе склалося надто легко.'

    nar 'Але чи означає це, що я знайшла вбивцю?'

    nar 'Чи просто знайшла того, на кого можна було все списати?'

    nar 'Можливо, у цій історії обманщиком був не вбивця...'

    nar 'а ти.'

    window hide

    scene black
    with fade

    pause 3.0

    $ MainMenu(confirm=False)()


label ending_miles:

    scene living_room
    with fade

    show miles angry

    player 'Майлз.'

    miles 'Ти серйозно?'

    player 'Твоя річ.'

    player 'Твої слова.'

    player 'Ти весь вечір був занадто спокійним.'

    miles 'Це не докази.'

    player 'Але їх достатньо.'

    miles 'Для кого?'

    $ persistent.ending5 = True

    play music ending

    nar 'Ніхто не відповідає.'

    nar 'Він продовжує щось говорити, але я вже не слухаю.'

    nar 'Я сама щойно вирішила, хто буде винним.'

    nar 'Не тому, що знала правду.'

    nar 'А тому, що мені потрібна була відповідь.'

    nar 'І найгірше...'

    nar 'Я знала, що він невинний.'

    nar 'То хто цього разу кого обдурив?'

    window hide

    scene black
    with fade

    pause 3.0

    return

label ending_mc:

    scene living_room
    with fade

    show miles angry

    player 'Майлз.'

    miles 'Справді?'

    player 'Усе вказує на нього. Його слова, його поведінка, знайдені докази...'

    miles 'Ні.'

    'Він навіть не дає мені договорити.'

    miles 'Ти дуже багато говориш про докази.'

    miles 'Але жодного разу не сказала, звідки вони взялися.'

    miles 'І ще одне.'

    miles 'Чому ти весь цей час була першою, хто їх знаходив?'

    'Він дивиться на інших.'

    miles 'Подумайте самі. Вона знала, куди йти.'

    miles 'Знала, що шукати.'

    miles 'І тепер просто називає мене вбивцею.'

    $ persistent.ending6 = True

    play music ending

    nar 'Я намагаюся заперечити.'

    nar 'Але вже пізно.'

    nar 'Усі слухають Майлза.'
    
    nar 'Цього разу моя брехня обернулася проти мене.'

    nar 'Я хотіла, щоб вони повірили в чужу провину.'

    nar 'Натомість вони почали бачити мою.'

    nar 'Майлз переміг мене моєю ж грою.'

    nar 'Мене забрала поліція.'

    nar 'Цього разу я не змогла нікого обдурити.'

    nar 'Я так старанно шукала винного, що не помітила, як сама стала ним.'

    window hide

    scene black
    with fade

    pause 3.0

    return