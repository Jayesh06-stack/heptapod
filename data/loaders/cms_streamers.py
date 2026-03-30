import uproot
import awkward as ak

def fetch_sample_data():
    with open("deployment/configs/dqm_thresholds.yaml", "r") as f:
        config = yaml.safe_load(f)

    file_url = config['detector_settings']['stream_url']
    min_pt = config['thresholds']['pt_min']

    print(f"---Connecting to {file_url}---")
    print(f"--- Filtering for Muons with PT > {min_pt} GeV ---")
    try:
        with uproot.open(file_url) as events:
            if "pt1" in events and "pt2" in events:
                data = events.arrays(["pt1", "pt2"], library="ak")
                filtered = data[(data.pt1 > min_pt) & (data.pt2 > min_pt)]
                print(f"Filtered {len(filtered)} valid events.")
            else:
                print(f"Error: Keys not found. Available: {events.keys()}")
    except Exception as e:
        print(f"Connection error: {e}")

if __name__ == "__main__":
    fetch_sample_data()
