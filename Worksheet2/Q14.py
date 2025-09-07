data = {1: 2.3, 2: 4.5, 3: 1.8, 4: 3.6}

# Find sensor IDs with readings above 3.0
id_check = [sensor_id for sensor_id, reading in data.items() if reading > 3.0]

print(id_check)