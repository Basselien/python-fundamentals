from pathlib import Path
from datetime import datetime

from sqlalchemy import exists

headlines = [
    "Fed holds rates steady amid inflation concerns",
    "Oil prices surge on supply cut fears",
    "Tech stocks rally as earnings beat expectations",
    "Dollar weakens against major currencies",
]

 
def save_headlines(headlines: list, directory: str) -> Path:
    Path(directory).mkdir(parents=True, exist_ok=True)
    filename = Path(directory) / f"{datetime.now().strftime('%Y-%m-%d')}.txt"
    with open(filename, 'w') as f:
        for headline in headlines:
            f.write(headline + '\n')
    return filename
    

def load_headlines(filepath: Path) -> list:
    headlines = []
    with open(filepath, 'r') as f:
        for line in f:
            headlines.append(line.strip())
    return headlines
            
filepath = save_headlines(headlines, "macro_data/headlines")
print(load_headlines(filepath))
 

