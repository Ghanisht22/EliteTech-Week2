import pandas as pd
from fpdf import FPDF
import os

# 1. Simulate Reading Data from a File
def create_sample_data(filename="sensor_logs.csv"):
    """Creates a sample CSV file to act as our data source."""
    data = {
        "Timestamp": ["10:00:01", "10:00:02", "10:00:03", "10:00:04", "10:00:05"],
        "Vibration_Level": [0.02, 0.05, 0.85, 0.03, 0.01], # Simulating IMU readings
        "Distance_mm": [1435, 1435, 1438, 1435, 1436]      # Simulating ToF sensor readings
    }
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print(f"Sample data written to {filename}")
    return filename

# 2. Analyze the Data
def analyze_data(filename):
    """Reads the CSV and calculates key metrics."""
    df = pd.read_csv(filename)
    
    # Simple analysis logic
    analysis = {
        "Total_Readings_Processed": len(df),
        "Max_Vibration_Recorded": df["Vibration_Level"].max(),
        "Average_Distance_mm": round(df["Distance_mm"].mean(), 2),
        # Flagging an anomaly if vibration spikes above a threshold
        "Anomalies_Detected": len(df[df["Vibration_Level"] > 0.5]) 
    }
    print("Data analysis complete.")
    return analysis

# 3. Generate the Formatted PDF
class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        # Title, centered
        self.cell(0, 10, 'Automated System Analysis Report', border=0, ln=1, align='C')
        self.ln(10)

    def footer(self):
        # Position at 1.5 cm from bottom
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        # Page number
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_pdf(analysis_results, output_filename="Automated_Report.pdf"):
    """Uses FPDF to construct and save the final report."""
    pdf = PDFReport()
    pdf.add_page()
    
    # Section Header
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Summary of Data Analysis:", ln=True)
    pdf.ln(5)

    # Body Text / Results
    pdf.set_font("Arial", size=11)
    for key, value in analysis_results.items():
        # Clean up the dictionary keys for reading
        formatted_key = key.replace('_', ' ')
        pdf.cell(0, 8, f"{formatted_key}: {value}", ln=True)

    # Save the file
    pdf.output(output_filename)
    print(f"Report successfully generated and saved as: {output_filename}")

if __name__ == "__main__":
    # Execute the workflow
    csv_file = create_sample_data()
    results = analyze_data(csv_file)
    generate_pdf(results)