import uproot
import awkward as ak

def fetch_sample_data():
    file_url = "https://scikit-hep.org/uproot3/examples/Zmumu.root:events"
    print("---Connecting to CMS sample stream---")
    try:
        with uproot.open(file_url) as events:
            if "pt1" in events and "pt2" in events:
                data = events.arrays(["pt1", "pt2"], library="ak")
                print(f"Success! Ingested {len(data)} events.")
                return data
            else:
                print(f"Error: Keys not found. Available: {events.keys()}")
    except Exception as e:
        print(f"Connection error: {e}")

if __name__ == "__main__":
    fetch_sample_data()
