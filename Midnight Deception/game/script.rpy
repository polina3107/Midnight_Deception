#region arriving in mansion

label start:
    scene house with fade

    $ letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ- АаБбВвГгҐґДдЕеЄєЖжЗзИиІіЇїЙйКкЛлМмНнОоПпРрСсТтУуФфХхЦцЧчШшЩщЬьЮюЯя'
    $ player_name = renpy.input('Як тебе звуть? {size=20}(Введіть ім\'я та натисніть Enter){/size}', length = 12, allow = letters).strip()
    if not player_name:
        $ player_name = 'Ліна'

    jump arrival

#endregion 

label add_evidence(item, place, notification_title, notification_text):

    if item not in investigation_inventory:
        $ investigation_inventory.append(item)
        '[notification_title]'
        $ renpy.notify('Доказ додано до твого інвентаря.')
        '[notification_text]'
    else:
        'Цей доказ уже є серед зібраних.'

    jump expression place

label examine_object(place, title=None, description='', hint=None):

    if title is not None:
        '[title]'

    '[description]'

    if hint is not None:
        '[hint]'

    jump expression place