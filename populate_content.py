import sqlite3

def populate():
    conn = sqlite3.connect("pregnancy.db")
    cursor = conn.cursor()

    # Variety lists to mix and match
    mom_actions = ["Focus on hydration", "Try some light stretching", "Eat small frequent meals", "Take a 10-minute walk", "Practice deep breathing", "Listen to calming music", "Journal your thoughts"]
    dad_actions = ["Offer a foot rub", "Prepare a healthy snack", "Clean the kitchen", "Fill her water bottle", "Check in on her mood", "Read a baby book", "Plan a quiet evening"]
    topics = ["brain development", "bone growth", "fingerprint formation", "sleep patterns", "heart health", "sensory skills", "lung strength"]

    print("Generating 280 unique days of variety...")

    for day in range(1, 281):
        # Pick a different tip based on the day number
        m_act = mom_actions[day % len(mom_actions)]
        d_act = dad_actions[day % len(dad_actions)]
        topic = topics[day % len(topics)]
        
        if day <= 91:
            m_msg = f"Day {day}: Essential {topic} is happening. {m_act} to support your energy."
            d_msg = f"Day {day}: Early days are tiring for her. {d_act} to help her rest."
        elif day <= 189:
            m_msg = f"Day {day}: Baby's {topic} is accelerating! {m_act} and enjoy the second trimester glow."
            d_msg = f"Day {day}: Baby can hear you! {d_act} and talk to the bump today."
        else:
            m_msg = f"Day {day}: Preparing for birth! Baby's {topic} is finishing up. {m_act}."
            d_msg = f"Day {day}: The big day is near. {d_act} and make sure the hospital bag is ready."

        cursor.execute("INSERT OR REPLACE INTO daily_tips (day, mom_tip, dad_tip) VALUES (?, ?, ?)", 
                       (day, m_msg, d_msg))

    conn.commit()
    conn.close()
    print("✅ Database refreshed with 280 distinct tips!")

if __name__ == "__main__":
    populate()