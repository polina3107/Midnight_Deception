#region investigation
label investigation:

    stop music fadeout 1
    play music main_theme

    scene guest_room with fade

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

#region investigation_kitchen
#endregion 

#region investigation_balcony
#endregion 

#region investigation_living_room
#endregion 

#region investigation_board
#endregion 