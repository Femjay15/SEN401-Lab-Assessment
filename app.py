from students import students
from utils.helpers import get_highest_score, get_lowest_score

def run_application():
    print("=== SEN 401: Demo Student Application Initialization ===")
    print(f"Total Loaded Students: {len(students)}")
    
    highest = get_highest_score(students)
    lowest = get_lowest_score(students)
    
    if highest and lowest:
        print(f"Highest Performing Student: {highest['name']} ({highest['score']})")
        print(f"Lowest Performing Student: {lowest['name']} ({lowest['score']})")
    print("=======================================================")

if __name__ == "__main__":
    run_application()
