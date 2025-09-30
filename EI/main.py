
import pandas as pd
import numpy as np
import math
import os

# Constants for data generation
INTERVAL_MS = 600_000  # 10-minute interval in milliseconds
SAMPLES_PER_DAY = 24 * 60 // 10  # 144 samples per day (every 10 minutes)
TRAINING_DAYS = 14  # Training data duration: 2 weeks
TEST_DAYS = 3  # Test data duration: 3 days
CHUNK_SIZE = 500  # Number of rows per CSV file

def generate_realistic_day(start_timestamp, day_index=0, variation_factor=2.0, season=1):
    """
    Generate data for a realistic day based on season and variation factor.

    Args:
        start_timestamp (int): Start timestamp of the day in milliseconds.
        day_index (int): Day index (to compute the day of the week).
        variation_factor (float): Factor to add variability to the measurements.
        season (int): Season (1=spring, 2=summer, 3=autumn, 4=winter).

    Returns:
        pd.DataFrame: DataFrame containing the day's data.
    """
    # Generate timestamps for each 10-minute sample
    timestamps = [start_timestamp + i * INTERVAL_MS for i in range(SAMPLES_PER_DAY)]
    minutes_of_day = np.arange(0, 1440, 10)  # Minutes since midnight

    # Define sunrise and sunset hours based on season
    if season == 2:  # Summer
        sunrise, sunset = 6*60, 20*60
    elif season == 4:  # Winter
        sunrise, sunset = 8*60, 18*60
    else:  # Spring/Autumn
        sunrise, sunset = 7*60, 19*60

    # Calculate light intensity based on solar cycle
    light = np.zeros(SAMPLES_PER_DAY)
    for i, minute in enumerate(minutes_of_day):
        if minute < sunrise or minute > sunset:
            light[i] = 0
        elif minute <= (sunrise + sunset) // 2:
            light[i] = 100 * (minute - sunrise) / ((sunset - sunrise) / 2)
        else:
            light[i] = 100 * (sunset - minute) / ((sunset - sunrise) / 2)

    # Calculate temperature with a sinusoidal variation
    temp_min, temp_max = 12 + 2*(season-1), 25 + 5*(season-1)
    temperature = temp_min + (temp_max - temp_min) * np.sin(np.pi * (minutes_of_day - sunrise) / (sunset - sunrise))
    temperature[minutes_of_day < sunrise] = temp_min + np.random.normal(0, 0.5, np.sum(minutes_of_day < sunrise))
    temperature[minutes_of_day > sunset] = temp_min + np.random.normal(0, 0.5, np.sum(minutes_of_day > sunset))

    # Calculate humidity based on temperature
    humidity = np.clip(90 - (temperature - temp_min) * (60 / (temp_max - temp_min)), 30, 90)

    # Add random noise to simulate reality
    light = np.clip(light + np.random.normal(0, 3 + variation_factor, size=light.shape), 0, 100)
    temperature = np.clip(temperature + np.random.normal(0, 0.5 + variation_factor/10, size=temperature.shape), -10, 45)
    humidity = np.clip(humidity + np.random.normal(0, 2 + variation_factor, size=humidity.shape), 0, 100)

    # Extract hours and minutes
    hours = minutes_of_day // 60
    minutes = minutes_of_day % 60
    weekday = np.full(SAMPLES_PER_DAY, day_index % 7)
    seasons = np.full(SAMPLES_PER_DAY, season)

    return pd.DataFrame({
        "timestamp": timestamps,
        "hour": hours,
        "minute": minutes,
        "weekday": weekday,
        "season": seasons,
        "light_percent": light.round(2),
        "humidity_percent": humidity.round(2),
        "temperature_celsius": temperature.round(2)
    })

def save_in_chunks(df, base_dir, base_filename, chunk_size=500):
    """
    Save a DataFrame into multiple CSV files of fixed size.

    Args:
        df (pd.DataFrame): The DataFrame to save.
        base_dir (str): Destination directory.
        base_filename (str): Base name for the files.
        chunk_size (int): Number of rows per file.
    """
    os.makedirs(base_dir, exist_ok=True)
    num_chunks = math.ceil(len(df) / chunk_size)
    for i in range(num_chunks):
        start = i * chunk_size
        end = start + chunk_size
        df_chunk = df.iloc[start:end]
        filename = os.path.join(base_dir, f"{base_filename}_part{i+1}.csv")
        df_chunk.to_csv(filename, index=False)
        print(f"File generated: {filename} ({len(df_chunk)} rows)")

# Generate training data
print("Generating training data...")
training_data = [
    generate_realistic_day(
        i * SAMPLES_PER_DAY * INTERVAL_MS,
        day_index=i,
        variation_factor=2,
        season=(i // 30) % 4 + 1
    )
    for i in range(TRAINING_DAYS)
]
df_training = pd.concat(training_data, ignore_index=True)

# Generate test data
print("Generating test data...")
test_data = [
    generate_realistic_day(
        i * SAMPLES_PER_DAY * INTERVAL_MS,
        day_index=i,
        variation_factor=5.0,
        season=(i // 30) % 4 + 1
    )
    for i in range(TEST_DAYS)
]
df_test = pd.concat(test_data, ignore_index=True)

# Save data in chunks
print("Saving data...")
save_in_chunks(df_training, "chunks/train", "train_realistic", CHUNK_SIZE)
save_in_chunks(df_test, "chunks/test", "test_realistic", CHUNK_SIZE)

print("All CSV files have been successfully generated in 'chunks/train/' and 'chunks/test/'.")
