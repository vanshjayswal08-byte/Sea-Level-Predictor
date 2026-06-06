import urllib.request

print("Downloading dataset...")
urllib.request.urlretrieve("https://raw.githubusercontent.com/freeCodeCamp/boilerplate-sea-level-predictor/main/epa-sea-level.csv", "epa-sea-level.csv")

print("Downloading test module...")
urllib.request.urlretrieve("https://raw.githubusercontent.com/freeCodeCamp/boilerplate-sea-level-predictor/main/test_module.py", "test_module.py")

print("Downloads complete!")