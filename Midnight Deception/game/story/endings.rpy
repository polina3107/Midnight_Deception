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

    show ann disgust 2 at ann_size, center

    mc 'Енн.'

    ann 'Ти справді думаєш, що це була я?'

    mc 'Твій амулет був у кабінеті Даніеля.'

    mc 'Там же залишився шарф.'

    mc 'А Віктор бачив дивну тінь, схожу на тебе.'

    ann angry 2 'І це все?'

    mc 'Цього достатньо.'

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

    show sophie sad at sophie_size, center

    mc 'Софі.'

    sophie scared 'Я не хотіла його смерті.'

    mc 'Тоді поясни лист.'

    sophie '...'

    mc 'Холодний чайник теж не дуже допомагає твоїй історії.'

    mc 'А твої власні слова про Даніеля лише підтвердили решту.'

    sophie angry 'Ти все одно вже вирішила.'

    mc 'Можливо.'

    play music ending

    nar 'Софі забрала поліція.'

    $ persistent.ending3 = True

    call end('kitchen')
#endregion 

#region ending4
label ending_victor:

    scene balcony
    with fade

    show victor scared at victor_size, center

    mc 'Віктор.'

    victor disgust 'Ти нічого не довела.'

    mc 'Ти схопився за ніж, коли я запитала про Даніеля.'

    mc 'На балконі залишилася кров.'

    mc 'А Софі підтвердила, що у вас були свої причини для конфлікту.'

    victor normal 'Це не означає, що я його вбив.'

    mc 'Але виглядає переконливо.'

    play music ending

    nar 'Віктора забрала поліція.'

    $ persistent.ending4 = True

    call end('balcony')
#endregion 

label end(location):
    scene black with fade

    pause 1.0

    scene expression location with fade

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

    $ renpy.full_restart(transition=Dissolve(1.5))


label ending_miles:

    scene living_room
    with fade

    show miles angry at victor_size, center
 
    mc 'Майлз.'

    miles 'Ти серйозно?'

    mc 'Твоя річ.'

    mc 'Твої слова.'

    mc 'Ти весь вечір був занадто спокійним.'

    miles 'Це не докази.'

    mc 'Але їх достатньо.'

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

    $ renpy.full_restart(transition=Dissolve(1.5))

label ending_mc:

    scene living_room
    with fade

    show miles normal at victor_size, center

    mc 'Майлз.'

    miles 'Справді?'

    mc 'Усе вказує на нього. Його слова, його поведінка, знайдені докази...'

    miles 'Ні.'

    'Він навіть не дає мені договорити.'

    miles 'Ти дуже багато говориш про докази.'

    miles 'Але жодного разу не сказала, звідки вони взялися.'

    miles 'І ще одне.'

    miles 'Чому ти весь цей час була першою, хто їх знаходив?'

    'Він дивиться на інших.'

    miles disgust 'Подумайте самі. Вона знала, куди йти.'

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

    $ renpy.full_restart(transition=Dissolve(1.5))