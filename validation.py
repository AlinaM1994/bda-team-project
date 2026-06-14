import pandas as pd

df = pd.read_csv("data.csv", sep="\t")

print("CSV loaded successfully")
print(df.head())

errors = []

#check at least 25 rows
if len(df) < 25:
    print("Validation failed: less than 25 rows")
else:
    print("Row count validation passed")

# Required values
required_columns = [
        "timestamp",
        "name",
        "raw_text_vosk",
        "text",
        "time_taken_sec",
        "num_words",
        "text_size_chars",
        "question_flag",
        "speech_rate_wps",
        "speaker_turn_id"
    ]
existing_columns = [col for col in required_columns if col in df.columns]

missing_columns = set(required_columns) - set(df.columns)

if missing_columns:
    print("Validation failed: missing columns:", missing_columns)
else:
    if df[existing_columns].isnull().values.any():
        print("Validation failed: missing required values")
    else:
        print("No missing required values")

# check timestamp is a valid datetime
if "timestamp" in df.columns:
    timestamp_check = pd.to_datetime(df["timestamp"], errors="coerce")

    for i, value in enumerate(timestamp_check, start=2):
        if pd.isna(value):
            errors.append(f"Row {i}: invalid timestamp value")

# print all collected errors
if errors:
    print("Validation failed:")
    for e in errors:
        print("-", e)
else:
    print("No missing required values")
    print("Timestamp validation passed")

# Numeric validation
numeric_columns = [
        "time_taken_sec", 
        "num_words", 
        "speech_rate_wps", 
        "speaker_turn_id"
    ]

for col in numeric_columns:
    if col in df.columns:
        if (df[col] <= 0).any():
                errors.append(f"{col} contains zero or negative values")
# Boolean check
if "question_flag" in df.columns:
    if not df["question_flag"].dropna().isin([True, False]).all():
        errors.append("question_flag contains invalid values")

# RESULT
if errors:
    print("\nValidation Failed:\n")
    for e in errors:
        print("-", e)
    
else:
    print("\nValidation Passed. Dataset is clean and ready for analysis!")
