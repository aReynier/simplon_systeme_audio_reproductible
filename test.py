from pydub import AudioSegment

song = AudioSegment.from_wav("sounds/monologue.wav")

song = AudioSegment.from_file("sounds/nature_background.flac")

backwards = song.reverse()

backwards.export("modified_monologue.wav", format="wav")
