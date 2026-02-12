from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import sqlite3
import os

app = FastAPI()

# FIX FOR CORS: This tells the browser to allow the connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if not os.path.exists("images"):
    os.makedirs("images")
app.mount("/images", StaticFiles(directory="images"), name="images")

def init_db():
    conn = sqlite3.connect("pregnancy.db")
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS daily_tips 
                      (day INTEGER PRIMARY KEY, mom_tip TEXT, dad_tip TEXT, fruit TEXT)''')
    
    # SAFETY CHECK: Add fruit column if user has an old database
    try:
        cursor.execute("ALTER TABLE daily_tips ADD COLUMN fruit TEXT")
    except:
        pass # Column already exists
        
    cursor.execute('''CREATE TABLE IF NOT EXISTS vitals 
                      (id INTEGER PRIMARY KEY AUTOINCREMENT, bp TEXT, hr TEXT)''')
    
    cursor.execute("SELECT COUNT(*) FROM daily_tips")
    if cursor.fetchone()[0] == 0:
        fruits = ["Poppy Seed", "Lentil", "Blueberry", "Raspberry", "Olive", "Prune", "Lime", "Lemon", "Apple", "Avocado", "Onion", "Mango", "Sweet Potato", "Banana", "Pomegranate", "Papaya", "Grapefruit", "Cantaloupe", "Eggplant", "Acorn Squash", "Butternut Squash", "Coconut", "Pineapple", "Cabbage", "Jicama", "Cauliflower", "Kale", "Leek", "Daikon Radish", "Winter Melon", "Lettuce", "Honey Dew", "Pumpkin", "Watermelon"]
        for d in range(1, 281):
            week = (d // 7)
            current_fruit = fruits[week] if week < len(fruits) else "Full Term Baby"
            cursor.execute("INSERT INTO daily_tips VALUES (?, ?, ?, ?)", 
                           (d, f"Day {d} Mom: Stay hydrated.", f"Day {d} Dad: Help out today!", current_fruit))
    conn.commit()
    conn.close()

init_db()

@app.get("/get-daily-update/{day}")
def get_daily_update(day: int):
    img_url = f"/images/{day}.jpg" if os.path.exists(f"images/{day}.jpg") else "/images/placeholder.jpg"
    conn = sqlite3.connect("pregnancy.db")
    cursor = conn.cursor()
    cursor.execute("SELECT mom_tip, dad_tip, fruit FROM daily_tips WHERE day = ?", (day,))
    result = cursor.fetchone()
    conn.close()
    return {
        "img": img_url,
        "mom": result[0] if result else "Keep going!",
        "dad": result[1] if result else "Support Mom!",
        "fruit": result[2] if result else "Growing"
    }

@app.post("/save-vitals")
async def save_vitals(bp: str = Form(...), hr: str = Form(...)):
    conn = sqlite3.connect("pregnancy.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO vitals (bp, hr) VALUES (?, ?)", (bp, hr))
    conn.commit()
    conn.close()
    return {"status": "success"}

@app.get("/get-vitals")
def get_vitals():
    conn = sqlite3.connect("pregnancy.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vitals ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return [{"id": r[0], "bp": r[1], "hr": r[2]} for r in rows]