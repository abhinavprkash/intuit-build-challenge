import os
import sys
import ssl
import certifi
import pandas as pd
from ucimlrepo import fetch_ucirepo

os.environ['SSL_CERT_FILE'] = certifi.where()
os.environ['REQUESTS_CA_BUNDLE'] = certifi.where()

# Target path: Task 2/src/test/resources/Online_Retail.csv
# We need to go up one level from 'utils' to 'Task 2', then to 'src/test/resources'
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET_DIR = os.path.join(BASE_DIR, "src", "test", "resources")
TARGET_FILE = os.path.join(TARGET_DIR, "Online_Retail.csv")

def download_and_convert():
    """
    Downloads the Online Retail dataset using ucimlrepo and converts it to CSV.
    """
    print(f"Target directory: {TARGET_DIR}")
    
    # Create directory if it doesn't exist
    if not os.path.exists(TARGET_DIR):
        print(f"Creating directory: {TARGET_DIR}")
        os.makedirs(TARGET_DIR)
    
    print("Fetching dataset from UCI ML Repository (ID=352)...")
    
    try:
        online_retail = fetch_ucirepo(id=352) 
        
        X = online_retail.data.features 
        y = online_retail.data.targets
        
        if online_retail.data.ids is not None:
             X = pd.concat([online_retail.data.ids, X], axis=1)
             
        if y is not None:
            X = pd.concat([X, y], axis=1)
            
        print(f"Saving to {TARGET_FILE}...")
        X.to_csv(TARGET_FILE, index=False)
        print("Done.")
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    download_and_convert()
