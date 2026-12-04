
# Student Data Analysis Using Python

## Project Overview

This project performs exploratory data analysis on a student dataset using Python.

It analyzes student information such as age, department, marks, and attendance.

The project demonstrates how raw data can be cleaned, analyzed, visualized, and converted into meaningful insights.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Openpyxl

## Project Structure

```text
Student_Data_Analysis/
│
├── dataset/
│   └── students.csv
│
├── output/
│   ├── cleaned_students.csv
│   ├── marks_graph.png
│   ├── department_graph.png
│   ├── marks_distribution.png
│   └── summary.txt
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Implementation Steps

1. Load the student dataset using Pandas.
2. Explore the dataset and understand its structure.
3. Identify missing values.
4. Handle missing numerical values using mean imputation.
5. Calculate average, maximum, and minimum marks.
6. Identify the top-performing student.
7. Perform department-wise analysis.
8. Generate graphs using Matplotlib.
9. Save the cleaned dataset.
10. Generate a final summary report.

## Key Findings

- Total students: 10
- Average marks: 86.11
- Maximum marks: 95
- Minimum marks: 72
- Top-performing student: Kiran
- Best-performing department: ECE
- Initially missing values: 3

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Student_Data_Analysis
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment on Windows

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the project

```bash
python main.py
```

## Conclusion

This project demonstrates the fundamental steps of a Python-based data analysis workflow, including data loading, data cleaning, statistical analysis, data visualization, and report generation.
