from pydub import AudioSegment

song = AudioSegment.from_wav("sounds/monologue.wav")

song_2 = AudioSegment.from_file("sounds/nature_background.mp3")

backwards = song.reverse()

mix = backwards.overlay(song_2)

mix.export("mix_test.wav", format="wav")
