## Навігація

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        ypos 460

        spacing gui.navigation_spacing

        if main_menu:
            textbutton _("Почати") action Start()
        else:
            textbutton _("Зберегти") action ShowMenu("save")

        textbutton _("Завантажити") action ShowMenu("load")
        textbutton _("Налаштування") action ShowMenu("preferences")
        textbutton _("Галерея") action ShowMenu("gallery")

        if _in_replay:
            textbutton _("Завершити повтор") action EndReplay(confirm=True)
        elif not main_menu:
            textbutton _("Головне меню") action MainMenu()

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
            textbutton _("Допомога") action ShowMenu("help")

        if main_menu:
            textbutton _("Вийти") action Quit(confirm=True)


style navigation_button_text:
    font "fonts/Montserrat-Medium.ttf"
    size 38
    kerning 1
    outlines []
    idle_color "#b4c3de"

style game_menu_outer_frame:
    background None


## Головне меню

screen main_menu():

    tag menu

    add Transform("gui/main_menu.png", size=(1920, 1080))

    text "MIDNIGHT\nDECEPTION":
        font "fonts/Cinzel-Regular.ttf"
        xpos 52
        ypos 50
        size 100
        kerning 4
        line_spacing -5
        color "#eaf2ff"
        outlines [(5, "#06102a", 0, 0)]

    use navigation


style mm_button is button:
    xalign 1.0
    padding (0, 6, 0, 6)

style mm_button_text is button_text:
    size 52
    kerning 3
    outlines []
    idle_color "#8fa3c4"
    hover_color "#ffffff"


## Галерея

screen gallery():

    tag menu

    use game_menu(_("Галерея")):

        $ gallery_items = [
            ("ending1", "police-small",        "Втеча"),
            ("ending2", "daniel_office-small", "Винна Енн"),
            ("ending3", "kitchen-small",       "Винна Софі"),
            ("ending4", "balcony-small",       "Винний Віктор"),
            ("ending5", "living_room-small",   "Винний невинний"),
            ("ending6", "guest_room-small",    "Винний гравець"),
        ]

        $ opened_count = len([k for k, t, n in gallery_items if getattr(persistent, k)])
        $ ending_label = "Кінцівки: %d з %d" % (opened_count, len(gallery_items))

        fixed:

            label ending_label:
                style "page_label"
                xalign 0.5

            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for key, thumb, title in gallery_items:

                    $ opened = getattr(persistent, key)

                    button:
                        action (g.Action(key) if opened else NullAction())
                        sensitive opened

                        has vbox

                        if opened:
                            add Transform(thumb, size=(384, 216)) xalign 0.5
                        else:
                            add Transform(GALLERY_LOCKED, size=(384, 216)) xalign 0.5

                        text (title if opened else "???"):
                            style "slot_time_text"


style gallery_caption is gui_text:
    xalign 0.5
    size 34
    kerning 2
    color "#8fa3c4"

init python:

    GALLERY_LOCKED = "images/bg/gallery/locked.png"

    def gallery_frame(w=400, h=225, b=3, c="#8ab4f8"):
        return Fixed(
            Solid(c + "22", xysize=(w, h)),
            Solid(c, xsize=w, ysize=b),
            Solid(c, xsize=w, ysize=b, yalign=1.0),
            Solid(c, xsize=b, ysize=h),
            Solid(c, xsize=b, ysize=h, xalign=1.0),
            xysize=(w, h)
        )

    def gallery_thumb(thumb, hover=False):
        w, h, b = 400, 225, 3
        c = "#8ab4f8"
        img = Transform(thumb, size=(w, h))

        if not hover:
            return img

        return Fixed(
            img,
            Solid("#8ab4f822", xysize=(w, h)),
            Solid(c, xsize=w, ysize=b),
            Solid(c, xsize=w, ysize=b, yalign=1.0),
            Solid(c, xsize=b, ysize=h),
            Solid(c, xsize=b, ysize=h, xalign=1.0),
            xysize=(w, h)
        )

style explore_back_button is choice_button:
    xalign 0.5
    yalign 1.0
    yoffset -90
    xsize 600

style explore_back_button_text is choice_button_text

init python:

    def sprite_glow(img, radius=5):
        glow = Transform(img, matrixcolor=BrightnessMatrix(0.7), blur=radius)
        return Fixed(glow, glow, img, fit_first=True)

default seen_investigation_hint = False
default seen_board_hint = False

screen hint_card(title, body, button=_("Зрозуміло")):

    modal True
    zorder 150

    key "dismiss" action Return()

    add Solid("#000000aa")

    frame:
        xalign 0.5
        yalign 0.5
        background "#101820ee"
        padding (60, 45)
        xmaximum 1100

        vbox:
            spacing 25

            text title:
                size 50
                color "#ffffff"
                xalign 0.5

            text body:
                size 30
                color "#dfe8f5"
                text_align 0.5
                xalign 0.5

            textbutton button style "choice_button":
                xalign 0.5
                xsize 500
                action Return()

style quick_button:
    activate_sound "audio/button_press.mp3"

style choice_button:
    activate_sound "audio/button_press.mp3"