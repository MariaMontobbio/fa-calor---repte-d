def temp_repte4():
    if input.temperature() > 22:
        basic.show_string("calor")
    else:
        basic.show_string("fred")
def despertador_repte5():
    if input.light_level() > 200:
        music._play_default_background(music.built_in_playable_melody(Melodies.ENTERTAINER),
            music.PlaybackMode.UNTIL_DONE)
    elif input.light_level() < 50:
        music._play_default_background(music.built_in_playable_melody(Melodies.FUNERAL),
            music.PlaybackMode.UNTIL_DONE)

def on_forever():
    temp_repte4()
    despertador_repte5()
basic.forever(on_forever)
