from midiutil import MIDIFile
import random
import os
import subprocess

def generate_music(mood):

    os.makedirs("generated_music", exist_ok=True)

    midi = MIDIFile(1)

    track = 0
    time = 0

    midi.addTrackName(track, time, mood)

    moods = {

        "Happy": {
            "tempo": 140,
            "notes": [60, 64, 67, 72]
        },

        "Sad": {
            "tempo": 70,
            "notes": [57, 60, 62, 65]
        },

        "Relax": {
            "tempo": 90,
            "notes": [60, 62, 65, 67]
        },

        "Energetic": {
            "tempo": 160,
            "notes": [60, 62, 64, 67, 72]
        }
    }

    selected_mood = moods[mood]

    tempo = selected_mood["tempo"]
    notes = selected_mood["notes"]

    midi.addTempo(track, time, tempo)

    channel = 0
    volume = 100

    current_time = 0

    for i in range(25):

        pitch = random.choice(notes)

        duration = random.choice([0.5, 1, 1.5])

        midi.addNote(
            track,
            channel,
            pitch,
            current_time,
            duration,
            volume
        )

        current_time += duration

    midi_path = f"generated_music/{mood.lower()}_music.mid"

    with open(midi_path, "wb") as output_file:
        midi.writeFile(output_file)

    return midi_path