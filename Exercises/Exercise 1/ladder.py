from pathlib import Path
import json
path = Path ('Exercises/Exercise 1/telemetry_db.json')
print("Welcome to Sim LadderBoard \n")
contents = path.read_text()
logins = json.loads(contents) 
for login, userinfo in logins.items():
    print(f"\nLaps Record {login}")
    for track, time in userinfo["tracks"].items():
        print(f"{track}, {time}")