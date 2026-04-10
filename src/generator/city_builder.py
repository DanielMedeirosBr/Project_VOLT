import pandas as pd
import random
import os

# Project VOLT - FicticionLand Foundation
# This script generates the master database of 300,000 Utility Consumers (UCs)

def build_city():
    print("Initializing FicticionLand City Builder...")
    if not os.path.exists('data'):
        os.makedirs('data')
        print("Folder 'data' created successfully!")
    
    total_units = 300000
    data = []

    # Sector distribution logic
    # Sector Alfa (Industrial): 3%
    # Sector Bravo (Commercial): 12%
    # Sector Charlie/Delta (Residential): 85%

    for i in range(total_units):
        # We'll generate a unique ID for each UC
        uc_id = f"UC-{i:06d}"
        
        # Logic to define the sector based on probability
        rand_val = random.random()
        
        if rand_val < 0.03:
            sector = "Alfa"
            u_type = "Industrial"
            # Industrial stays in the center-north (0-5km)
            x = random.uniform(0, 5)
            y = random.uniform(0, 5)
        elif rand_val < 0.15: # 0.03 + 0.12
            sector = "Bravo"
            u_type = "Commercial"
            x = random.uniform(5, 10)
            y = random.uniform(5, 10)
        else:
            sector = "Delta" # Let's start with Delta for residential
            u_type = "Residential"
            x = random.uniform(0, 20)
            y = random.uniform(0, 20)

        data.append([uc_id, sector, u_type, x, y])

    # Creating the DataFrame
    df = pd.DataFrame(data, columns=['uc_id', 'sector', 'type', 'coord_x', 'coord_y'])
    
    # Save to data folder
    df.to_csv('data/ficticionland_units.csv', index=False)
    print(f"Success! {total_units} units generated in data/ficticionland_units.csv")

if __name__ == "__main__":
    build_city()