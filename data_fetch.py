import os
import kagglehub

# Dataset classes: names: ['aircraft', 'fish', 'other', 'shipwreck']


os.environ["KAGGLEHUB_CACHE"] = "/home/rhea/Documents/Projects/Sonar"

# Add force_download=True inside the argument list
path = kagglehub.dataset_download(
    "enochkwatehdongbo/seabedobjects-klsg-dataset", 
    force_download=True
)

print("Dataset files downloaded to:", path)