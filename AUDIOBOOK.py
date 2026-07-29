from tkinter.filedialog import askopenfilename

import pyttsx3
from PyPDF2 import PdfReader


book = askopenfilename(title="Select a PDF")

if not book:
    raise SystemExit("No PDF selected.")

reader = PdfReader(book)
player = pyttsx3.init()

for page in reader.pages:
    text = page.extract_text() or ""
    if text.strip():
        player.say(text)

player.runAndWait()