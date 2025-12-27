import sys
sys.path.insert(0, "/opt/airflow")
try:
    print("Attempting to import etls.extract...")
    from etls.extract import pipeline_runner
    print("Import Successful!")
except ImportError as e:
    print(f"Import Failed: {e}")
except Exception as e:
    print(f"An error occurred: {e}")
