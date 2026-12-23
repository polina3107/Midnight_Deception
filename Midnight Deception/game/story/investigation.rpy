#region investigation
label investigation:

    scene guest_room with fade

    if not seen_investigation_hint:
        $ seen_investigation_hint = True
        call screen hint_card(
            "Збирай докази",
            "Оглядай кімнати й розмовляй із підозрюваними. Усе, що здається важливим, потрапляє до твого інвентаря. Коли збереш достатньо, відкрий дошку розслідування."
        )

    jump menu

label menu:
    menu:
        "Піти в кабінет Даніеля.":
            jump investigation_office

        "Піти на кухню.":
            jump investigation_kitchen

        "Вийти на балкон.":
            jump investigation_balcony

        "Піти у вітальню.":
            jump investigation_living

        "Відкрити дошку розслідування.":
            jump investigation_board
#endregion 