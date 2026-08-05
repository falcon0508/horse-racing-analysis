import pandas as pd
import os

def analyze_csv_to_file(file_path, output_file, max_unique_display=10):
    df = pd.read_csv(file_path)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"Loaded file: {file_path}\n")
        f.write(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns\n\n")

        for col in df.columns:
            f.write(f"--- Column: {col} ---\n")

            # Data type (pandas)
            dtype = df[col].dtype
            f.write(f"Data Type (pandas): {dtype}\n")

            # Python type sample
            non_null = df[col].dropna()
            if not non_null.empty:
                py_type = type(non_null.iloc[0])
            else:
                py_type = "N/A"
            f.write(f"Python Type Sample: {py_type}\n")

            # Null count
            null_count = df[col].isnull().sum()
            f.write(f"Null Count: {null_count}\n")

            # Unique values
            unique_vals = non_null.unique()
            num_unique = len(unique_vals)
            f.write(f"Unique Values Count: {num_unique}\n")

            if num_unique <= max_unique_display:
                f.write(f"Unique Values: {unique_vals}\n")
            else:
                f.write(f"First {max_unique_display} Unique Values: {unique_vals[:max_unique_display]}\n")

            # Sample values
            sample_vals = df[col].head(5).tolist()
            f.write(f"Sample Values: {sample_vals}\n")

            f.write("\n")

    print(f"Analysis written to {output_file}")


folder = "cleaned_data"
os.makedirs("cleaned_analysis", exist_ok=True)

for file in os.listdir(folder):
    print(f"Analyzing file: {file}")
    output_name = os.path.join("cleaned_analysis", f"{file[:-4]}_analysis.txt")
    analyze_csv_to_file(os.path.join(folder, file), output_name)