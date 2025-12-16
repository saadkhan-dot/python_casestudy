import csv
from gradebook_class import GradeBook 
import matplotlib.pyplot as plt

def load_data_from_csv(filename='grades.csv'):
    """Loads grade records from the CSV file."""
    marks = []
    
    try:
        with open(filename, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                if 'mark' in row:
                    marks.append(row['mark'])
    except FileNotFoundError:
        print(f"FATAL ERROR: The file {filename} was not found. Check your file path.")
        return None
    except Exception as e:
        print(f"An unexpected error occurred during CSV loading: {e}")
        return None

    return marks

# --- VISUALIZATION FUNCTION MOVED HERE TO RESOLVE NAMERROR ---
def visualize_grades(marks, distribution_data):
    """
    Creates a histogram of marks and a pie chart of grade distribution.
    """
    print("\n--- Generating Visualizations ---")
    
    # --- 1. Histogram of Marks ---
    plt.figure(figsize=(12, 5))
    
    plt.subplot(1, 2, 1) 
    plt.hist(marks, bins=10, edgecolor='black', alpha=0.7, color='skyblue')
    plt.title('Distribution of Student Marks (Histogram)')
    plt.xlabel('Mark')
    plt.ylabel('Frequency')
    plt.grid(axis='y', alpha=0.5)

    # --- 2. Pie Chart of Grade Distribution ---
    plt.subplot(1, 2, 2) 
    
    # Filter out grades with 0 students to keep the chart clean
    sizes = [s for s in distribution_data.values() if s > 0]
    labels = [l for l, s in zip(distribution_data.keys(), distribution_data.values()) if s > 0]
    
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90, wedgeprops={'edgecolor': 'black'})
    plt.title('Grade Distribution (Pie Chart)')
    
    plt.tight_layout()
    plt.show() # This displays the generated plots
    print("Visualizations displayed successfully.")
# -------------------------------------------------------------

def main():
    print("\n--- Starting Grade Analyzer ---")
    
    # A. Load the raw data
    raw_marks = load_data_from_csv()

    if raw_marks is None:
        print("Cannot proceed due to data loading failure.")
        return

    # B. Instantiate the GradeBook 
    class_name = "ITM-CS101"
    grade_book = GradeBook(class_name, raw_marks)

    # C. Process and Validate the grades using the decorator
    grade_book.process_grades(grade_book.raw_grades) 
    
    # D. Calculate Distribution and Stats (Tracking Logic)
    grade_book.calculate_grade_distributions()
    grade_book.class_stats()

    # E. Export Report (Deliverables)
    grade_book.export_report()
    
    # F. Visualization (Requirement: Histogram + Pie Chart)
    visualize_grades(grade_book.processed_grades, grade_book.grade_summary['distribution'])

    print("\n--- Data Analysis and Reporting Complete ---")
    
if __name__ == "__main__":
    main()