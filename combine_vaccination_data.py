import pandas as pd
from pathlib import Path


DATA_FOLDER = Path("spreadsheets")
OUTPUT_FILE = "vaccination.csv"

files = [
    f for f in DATA_FOLDER.glob("*.xlsx")
    if not f.name.startswith("~$")
]
all_data = []

for file in files:
    print(f"Reading {file.name}")

    try:
        # Government spreadsheets have inconsistent sheet names;
        # all data lives in the first worksheet.
        df = pd.read_excel(
            file,
            sheet_name=0,   # first worksheet
            skiprows=7,
            engine='openpyxl'
        )
    except Exception as e:
        print(f"FAILED: {file.name}")
        print(e)
        continue


    df = df[
        [
            "State",
            "SA3_Code",
            "SA3_Name",
            "Age Group",
            "% Fully"
        ]
    ]

    # Keep geography identifiers as strings
    df["SA3_Code"] = (
        df["SA3_Code"]
        .astype(str)
        .str.zfill(5)
    )
    
    all_data.append(df)

# Combine all states
vaccinations = pd.concat(
    all_data,
    ignore_index=True
)


# Remove rows without a region
vaccinations = vaccinations[
    vaccinations["SA3_Name"] != "Not mapped"
]


# Make sure percentage is numeric
vaccinations["% Fully"] = pd.to_numeric(
    vaccinations["% Fully"],
    errors="coerce"
)

vaccinations.to_csv(
    OUTPUT_FILE,
    index=False
)


print("Done!")
print(vaccinations.head())
print(vaccinations.shape)