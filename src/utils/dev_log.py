import datetime
import os

def record_log(entry_title, details):
    """
    Appends a professional development entry to the PROJECT_VOLT_DEV_LOG.md
    
    Args:
        entry_title (str): The main milestone achieved.
        details (str): Technical details, metrics, or observations.
    """
    log_file = 'docs/PROJECT_VOLT_DEV_LOG.md'
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Ensure the docs directory exists
    if not os.path.exists('docs'):
        os.makedirs('docs')

    # Markdown template for the log entry
    log_entry = f"""
---
### {timestamp} - {entry_title}
**Engineer:** Daniel Henrique de Medeiros
**Status:** Operational

#### Technical Details:
{details}

"""

    # Check if file exists to add a header if it's the first time
    file_exists = os.path.isfile(log_file)

    with open(log_file, 'a', encoding='utf-8') as f:
        if not file_exists:
            f.write("# 📝 Project VOLT - Official Development Audit Trail\n")
            f.write("Systematic record of grid architecture and data intelligence milestones.\n")
        
        f.write(log_entry)
    
    print(f" Log entry '{entry_title}' successfully recorded in {log_file}")

if __name__ == "__main__":
    # Test entry for our current milestone
    milestone = "Grid Infrastructure Analysis Execution"
    results = (
        "- Total Grid Extension: 5,019,630.38 km\n"
        "- Total Estimated CAPEX: $29,063,453,871.52\n"
        "- Data Source: data/grid_infrastructure_summary.csv\n"
        "- Logic: Manhattan Distance with 1.15 Routing Factor."
    )
    record_log(milestone, results)