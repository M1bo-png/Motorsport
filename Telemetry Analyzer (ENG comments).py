# Create an empty dictionary to store results for all drivers
# Key = driver name, Value = list of their lap times
races = {}

# The file race_results.csv should contain data about drivers and their laps in csv format
# Open CSV file with race results
# "r" = read mode, encoding="utf-8" = support for Russian letters
with open("race_results.csv", "r", encoding="utf-8") as file:
    lines = file.readlines()  # Read all file lines into a list

# Iterate through file lines starting from the second one (skip header)
for line in lines[1:]:
    # Check if the line is not empty (skip empty lines)
    if not line.strip():
        continue
    
    # Split the line by comma into driver name and lap time
    name, lap = line.strip().split(",")
    
    # Remove quotes and spaces from the lap time value
    lap = lap.replace('"', '').strip()
    
    # Try to convert string to a number (float)
    try:
        lap = float(lap)
    except ValueError:
        # If conversion failed, print error and move to the next line
        print("Error in line:", line)
        continue

    # If driver is not yet in the dictionary, create an empty list for them
    if name not in races:
        races[name] = []
    
    # Add lap time to the driver's list
    races[name].append(lap)

# Display loaded data
print(races)

# COMMENTED OUT: Manual input of drivers and their laps
"""
num_racers = int(input("How many drivers are participating? "))

name = input(f"Enter driver name {i+1}: ")
races[name] = []

# Input laps for each participant
for racer in races:
    print(f"\n--- Entering laps for {racer} ---")
    while True:
        try:
            lap = float(input(f"Enter lap for {racer} (0 to exit): "))
            if lap == 0:
                break
            if lap < 0:
                print("Time cannot be negative. Try again.")
                continue
            races[racer].append(lap)
        except ValueError:
            print("Error! Enter a numeric value.")
"""

# ========== RACE RESULTS ANALYSIS ==========

# Display header for results section
print("\n\n=== RACE RESULTS ===\n")

# Iterate through each driver and their laps
for racer, laps in races.items():
    # Check if driver has laps
    if laps:
        # Find the best lap (minimum time)
        best_lap = min(laps)
        
        # Find the worst lap (maximum time)
        worst_lap = max(laps)
        
        # Calculate average lap time
        avg_lap = sum(laps) / len(laps)
        
        # Display driver information
        print(f"--- {racer} ---")
        print(f"Best lap: {best_lap:.2f} sec")
        print(f"Worst lap: {worst_lap:.2f} sec")
        print(f"Average time: {avg_lap:.2f} sec")
        print(f"Number of laps: {len(laps)}")
        
        # Calculate the difference between best and worst lap (stability indicator)
        print(f"Difference between best and worst lap: {worst_lap - best_lap:.2f} sec")
        stability = worst_lap - best_lap
        
        # Display driver's stability rating based on time difference
        if stability <= 1.0:
            print(f"Driver stability rating: High stability")
        elif stability <= 3.0:
            print(f"Driver stability rating: Medium stability")
        else:
            print(f"Driver stability rating: Low stability")
    else:
        # If driver has no laps, display this message
        print(f"{racer}: No laps entered\n")

# ========== DETERMINING THE WINNER ==========

# Initialize variables to store information about the winner
winner = None  # Winner's name
best_overall = None  # Best overall lap of all drivers

# Iterate through each driver and their laps
for racer, laps in races.items():
    # Check if driver has laps
    if laps:
        # Find the driver's best lap
        best_lap = min(laps)
        
        # If this is the first driver or their lap is better than the previous record
        if best_overall is None or best_lap < best_overall:
            best_overall = best_lap  # Update overall record
            winner = racer  # Update winner's name

# ========== CALCULATING F1-STYLE RATING ==========

# Display header for rating section
print("\n=== F1-STYLE RATING ===")

# Check that we have a winner and the best overall lap
if winner and best_overall is not None:
    # Create a list to store tuples (driver name, rating)
    ratings = []
    
    # Iterate through each driver and calculate their rating
    for racer, laps in races.items():
        if laps:
            # Find the driver's best lap
            best_lap = min(laps)
            
            # Calculate the difference between winner's best lap and this driver's lap
            delta = abs(best_overall - best_lap)
            
            # Calculate rating using formula: 100 - (difference * 10)
            # Winner will get 100 points, others less
            score = 100 - (delta * 10)
            
            # Add tuple (driver name, rating) to the list
            ratings.append((racer, score))
        else:
            # If driver has no laps, their rating = 0
            ratings.append((racer, 0))
    
    # Sort list by rating (second element of tuple)
    # reverse=True means sorting from highest to lowest (best on top)
    ratings.sort(key=lambda x: x[1], reverse=True)
    
    # Display top rating with place numbering
    print("\n🏆 TOP RATING:\n")
    
    # Iterate through sorted list with place numbers (starting from 1)
    for rank, (racer, score) in enumerate(ratings, 1):
        print(f"{rank}. {racer}: {score:.0f} / 100")
else:
    # If no data to calculate rating, display error message
    print("No data to determine rating")