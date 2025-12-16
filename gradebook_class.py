# gradebook_class.py
import statistics
import json
import csv
from grade_utils import validate_mark_decorator

class GradeBook:
    def __init__(self, class_name, raw_grades):
        self.class_name = class_name
        self.raw_grades = raw_grades
        self.processed_grades = []
        self.grade_summary = {}

    @validate_mark_decorator 
    def process_grades(self, grades):
        """Processes and stores the cleaned, validated grades."""
        # The list 'grades' here is already clean thanks to the decorator!
        self.processed_grades = grades
        
        print(f"Success: GradeBook processing completed. {len(self.processed_grades)} valid marks retained.")
        return self.processed_grades

    def calculate_grade_distributions(self):
        """Calculates the frequency of grades (A, B, C, D, F) using List Comprehensions."""
        
        if not self.processed_grades:
            return {}
            
        # Define grade cutoffs (Example cutoffs)
        A_cutoff, B_cutoff, C_cutoff, D_cutoff = 90, 80, 70, 60
        
        # Use list comprehensions for efficient filtering (Requirement: List comprehensions)
        grades = {}
        grades['A'] = len([mark for mark in self.processed_grades if mark >= A_cutoff])
        grades['B'] = len([mark for mark in self.processed_grades if B_cutoff <= mark < A_cutoff])
        grades['C'] = len([mark for mark in self.processed_grades if C_cutoff <= mark < B_cutoff])
        grades['D'] = len([mark for mark in self.processed_grades if D_cutoff <= mark < C_cutoff])
        grades['F'] = len([mark for mark in self.processed_grades if mark < D_cutoff])
        
        self.grade_summary['distribution'] = grades
        print(f"Grade distribution calculated: {grades}")
        return grades

    def class_stats(self):
        """Calculates mean, median, and standard deviation of valid grades."""
        
        if not self.processed_grades:
            return {"error": "No valid grades to calculate stats."}
            
        stats = {}
        
        # The average calculation uses a lambda function (Requirement: Lambda for grade calculations)
        get_mean = lambda grades: sum(grades) / len(grades) if grades else 0
        stats['mean'] = get_mean(self.processed_grades)
        
        # Use the statistics module for the others
        stats['median'] = statistics.median(self.processed_grades)
        stats['std_dev'] = statistics.stdev(self.processed_grades)
        stats['count'] = len(self.processed_grades)
        
        self.grade_summary['stats'] = stats
        print(f"Stats calculated: Mean={stats['mean']:.2f}, Median={stats['median']:.2f}, Count={stats['count']}")
        return stats
    
    def export_report(self):
        """Exports grade_summary to grade_summary.json (Requirement) and a simple CSV report."""
        
        # 1. Export to JSON (grade_summary.json)
        json_filename = 'grade_summary.json'
        try:
            with open(json_filename, 'w') as f:
                json.dump(self.grade_summary, f, indent=4)
            print(f"Report exported to {json_filename}")
        except Exception as e:
            print(f"Error exporting JSON report: {e}")
            
        # 2. Export simple CSV report
        # Here we only export the stats for simplicity, as per the report requirement
        csv_filename = 'class_report.csv'
        try:
            with open(csv_filename, 'w', newline='') as f:
                writer = csv.writer(f)
                stats = self.grade_summary.get('stats', {})
                
                # Write header
                writer.writerow(['Statistic', 'Value'])
                
                # Write data
                for key, value in stats.items():
                    writer.writerow([key, value])
            print(f"Report exported to {csv_filename}")
        except Exception as e:
            print(f"Error exporting CSV report: {e}")