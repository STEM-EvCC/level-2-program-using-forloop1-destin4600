mission_names = ['Apollo 11', 'Challenger', 'Curiosity Rover', 'Viking 1', 'Mars Pathfinder', 'Hubble Telescope', 'Apollo 13']
mission_years = [1969, 1986, 2012, 1975, 1996, 1990, 1970]
mission_success = [True, False, True, True, True, True, False]
total = 0
success_count = 0

print("Missions before 2000:")
for i in range(len(mission_names)):
    total = total + 1
    
    if mission_success[i] == True:
        success_count = success_count + 1
    
    if mission_years[i] < 2000:
        print(mission_names[i])

success_rate = (success_count / total) * 100

print("")
print("Total number of missions:", total)
print("Number of successful missions:", success_count)
print("Success rate:", round(success_rate, 2), "%")

