import os

LINE = "u up? 3am, third visit — you're eating shredded cheese by the handful in my light like a raccoon with a mortgage."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
