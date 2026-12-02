from pathlib import Path
import json
path = Path ('Exercises/Exercise 1/telemetry_db.json')
print("Welcome to Sim LadderBoard \n")
contents = path.read_text()
logins = json.loads(contents) 
ladderboard = {}
for login, userinfo in logins.items():
    for track, time in userinfo["tracks"].items():
        if track not in ladderboard:
            ladderboard[track] = {login:time}
        else:
            ladderboard[track][login] = time
for track, driver in ladderboard.items():
    print(f"Lap: {track}")
    for pilot, time in sorted(driver.items(), key=lambda d: d[1]):
        print(f"Driver: {pilot}, Time: {time}")          