import sqlite3

conn = sqlite3.connect('farm2market.db')
c = conn.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS crop_recommendation_rules (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    crop_name TEXT NOT NULL,
    ideal_season TEXT,
    ideal_soil TEXT,
    min_temp REAL,
    max_temp REAL,
    market_demand TEXT DEFAULT 'Medium'
)''')

c.execute('''CREATE TABLE IF NOT EXISTS crop_ratings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    crop_id INTEGER NOT NULL,
    user_id TEXT NOT NULL,
    rating INTEGER CHECK(rating >= 1 AND rating <= 5),
    review_text TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(crop_id, user_id),
    FOREIGN KEY(crop_id) REFERENCES crop_prices(id)
)''')

c.execute('''CREATE TABLE IF NOT EXISTS historical_prices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    crop_id INTEGER,
    price REAL,
    recorded_date DATE,
    FOREIGN KEY(crop_id) REFERENCES crop_prices(id)
)''')

# Insert sample rules
c.execute("SELECT COUNT(*) FROM crop_recommendation_rules")
if c.fetchone()[0] == 0:
    rules = [
        ('Wheat', 'Rabi', 'Loamy', 10, 25, 'High'),
        ('Rice', 'Kharif', 'Clay', 20, 35, 'High'),
        ('Tomato', 'Zaid', 'Sandy Loam', 15, 30, 'Medium'),
        ('Potato', 'Rabi', 'Sandy', 15, 20, 'High'),
        ('Onion', 'Rabi', 'Loamy', 15, 30, 'Medium')
    ]
    for r in rules:
        c.execute("INSERT INTO crop_recommendation_rules (crop_name, ideal_season, ideal_soil, min_temp, max_temp, market_demand) VALUES (?, ?, ?, ?, ?, ?)", r)

conn.commit()
conn.close()
print("Database updated successfully.")
