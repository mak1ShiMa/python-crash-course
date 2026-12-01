from pathlib import Path
from module_driver_profile import DriverProfile
from module_F1_Driver import F1Driver
import json
path = Path ('Exercises/Exercise 1/telemetry_db.json')
print("Welcome to SimRace Tracking Telemetry DB\n")
active = True
while active:
    contents = path.read_text()
    logins = json.loads(contents) 
    login = input("Let me know your name:\n")
    if login in logins:
        print(f"Welcome to the SimRace Tracking Telemetry {login.upper()}\n")
        print("Let me know for the record what track you drove today and what your lap time in seconds?:\nPut 'q' to quit")
        db_active = True #flagging
        userinfo = logins[login]
        name = login.upper()
        game = userinfo["game"]
        wheel_hardware = userinfo["wheel"]
        track_record = userinfo["tracks"]
        print(f"your track record: {track_record} \n in game. {game}")
        lap_time = input("New Lap time in seconds\n?")  #prept inputs
        lap_time = float(lap_time)
        track = input("Track name?\n")
        my_lap = DriverProfile(name, game, wheel_hardware)
        while db_active:
            my_lap.record_lap_time(track, lap_time) #storing into db data [defined my key to which I will assign values =]
            print(f"Data we received so far: {my_lap.lap_times_db}") #checking is it works
            track_record[track] = lap_time
            repeat = input("Would you like to let more data (yes/no)")
            if repeat == 'no':
                db_active = False  #stoping the loop
                print("|||||RESULT|||||")
                for t, lt in track_record.items(): # I missed this step trying to make trio nam3,ag3,prog_lang instead of pair
                    print(f"track: {t}")
                    print(f"track: {lt}")
    else:
        primary_game = input("Let me know your primary game:\n")
        wheel_hardware = input("What wheel hardware you use?(moza, logitech, fnatec..)\n")
        print(f"Your login is:\n{login}")
        logins[login] = {"game": primary_game, "wheel": wheel_hardware, "tracks":{}}
    contents = json.dumps(logins)
    with open(path, 'w') as f:
        f.write(f"{contents}\n")
    user_choice = input("Press 'q' to quit or any key to continue: ")
    if user_choice == 'q':
        active = False



        