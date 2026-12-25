
import sys
import subprocess
from pathlib import Path

folder = Path(__file__).parent
libs = folder / "libs"

# Install Pillow locally if it isn't already installed
sys.path.insert(0, str(libs))

try:
    from PIL import Image
except ImportError:
    subprocess.check_call([
        sys.executable, "-m", "pip", "install",
        "--target", str(libs), "Pillow"
    ])

    sys.path.insert(0, str(libs))
    from PIL import Image

# Resize all PNGs
for file in folder.glob("*.png"):
    with Image.open(file) as image:
        resized = image.resize((200,300))
        resized.save(file)

    print(f"Resized: {file.name}")

print("Done!")
