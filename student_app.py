"""
Student Data Application - LO4 Part A prototype
Loads student marks from a CSV file, works out each student's average,
decides Pass/Fail and prints a summary of class performance.

Run from the terminal:  python student_app.py
"""

import pandas as pd

DATA_FILE = "students.csv"
SUBJECTS = ["maths", "english", "science", "computing"]
PASS_MARK = 50          # an average of 50 or more is a pass


# ---------- FR1: load the dataset ----------
def load_data(path=DATA_FILE):
    """Load the CSV file. Returns None if the file cannot be found."""
    try:
        df = pd.read_csv(path)
    except FileNotFoundError:
        print(f"Error: '{path}' was not found. Check the file name and folder.")
        return None

    # Validation: marks must be numbers between 0 and 100.
    # Anything else (e.g. 105 or a typo) is turned into a blank so it
    # does not distort the average.
    for subject in SUBJECTS:
        df[subject] = pd.to_numeric(df[subject], errors="coerce")
        df.loc[(df[subject] < 0) | (df[subject] > 100), subject] = None

    print(f"Loaded {len(df)} students from '{path}'.")
    return df


# ---------- FR2: display student information ----------
def display_students(df):
    """Print every student and their marks."""
    print(df.to_string(index=False))


# ---------- FR3: calculate the average mark ----------
def calculate_average(df):
    """Add an 'average' column (mean of the subjects, blanks ignored)."""
    df["average"] = df[SUBJECTS].mean(axis=1).round(2)
    return df


# ---------- FR4: decide Pass or Fail (feature branch) ----------
def check_pass_fail(df, pass_mark=PASS_MARK):
    """Add a 'result' column: Pass if average >= pass_mark, else Fail."""
    df["result"] = df["average"].apply(lambda avg: "Pass" if avg >= pass_mark else "Fail")
    return df


# ---------- main program (temporary, menu added later) ----------
def main():
    df = load_data()
    if df is None:
        return
    df = calculate_average(df)
    df = check_pass_fail(df)
    display_students(df[["student_id", "name", "average", "result"]])


if __name__ == "__main__":
    main()
