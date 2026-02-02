import pandas as pd
import glob
import os

folder_path = "./results/"

output_file = "combined_tokeniser.xlsx"

csv_files = glob.glob(os.path.join(folder_path, "*.csv"))

with pd.ExcelWriter(output_file, engine="xlsxwriter") as writer:
    for file in csv_files:
        df = pd.read_csv(file)
        sheet_name = os.path.splitext(os.path.basename(file))[0][:31]
        df.to_excel(writer, sheet_name=sheet_name, index=False)
