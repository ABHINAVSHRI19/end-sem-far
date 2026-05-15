from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_cors import CORS
import sqlite3
from datetime import datetime
import os
from werkzeug.security import generate_password_hash, check_password_hash
import requests
import json

app = Flask(__name__)
app.secret_key = 'farm2market_secret_key_2024'  # Change this in production
CORS(app)

# Database setup
def init_db():
    conn = sqlite3.connect('farm2market.db')
    c = conn.cursor()
    
    # Crop prices table
    c.execute('''CREATE TABLE IF NOT EXISTS crop_prices
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  crop_name TEXT NOT NULL,
                  crop_name_hindi TEXT,
                  local_rate REAL,
                  commercial_rate REAL,
                  industrial_rate REAL,
                  unit TEXT DEFAULT 'kg',
                  last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    # Farmer listings table
    c.execute('''CREATE TABLE IF NOT EXISTS farmer_listings
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  farmer_name TEXT NOT NULL,
                  crop_name TEXT NOT NULL,
                  quantity REAL NOT NULL,
                  quantity_unit TEXT DEFAULT 'kg',
                  expected_price REAL NOT NULL,
                  location TEXT NOT NULL,
                  phone TEXT NOT NULL,
                  status TEXT DEFAULT 'active',
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    # Admin table
    c.execute('''CREATE TABLE IF NOT EXISTS admin_users
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  username TEXT UNIQUE NOT NULL,
                  password_hash TEXT NOT NULL,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
                  
    # New Tables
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
    
    # Check if admin exists, if not create default admin
    c.execute("SELECT * FROM admin_users WHERE username='admin'")
    if not c.fetchone():
        # Default admin credentials: username: admin, password: admin123
        admin_hash = generate_password_hash('admin123')
        c.execute("INSERT INTO admin_users (username, password_hash) VALUES (?, ?)",
                  ('admin', admin_hash))
    
    # Insert sample crop prices if table is empty
    c.execute("SELECT COUNT(*) FROM crop_prices")
    if c.fetchone()[0] == 0:
        sample_crops = [
            ('Wheat', 'गेहूं', 25, 28, 32),
            ('Rice', 'चावल', 35, 40, 45),
            ('Tomato', 'टमाटर', 20, 25, 30),
            ('Potato', 'आलू', 15, 18, 22),
            ('Onion', 'प्याज', 18, 22, 28),
            ('Cotton', 'कपास', 55, 60, 68),
            ('Sugarcane', 'गन्ना', 8, 10, 12),
            ('Soybean', 'सोयाबीन', 42, 48, 55),
            ('Corn', 'मक्का', 18, 22, 26),
            ('Cabbage', 'पत्तागोभी', 12, 15, 18)
        ]
        
        for crop in sample_crops:
            c.execute('''INSERT INTO crop_prices 
                        (crop_name, crop_name_hindi, local_rate, commercial_rate, industrial_rate)
                        VALUES (?, ?, ?, ?, ?)''', crop)
                        
    # Insert sample recommendation rules if empty
    c.execute("SELECT COUNT(*) FROM crop_recommendation_rules")
    if c.fetchone()[0] == 0:
        rules = [
            ('Wheat', 'Rabi', 'Loamy', 10, 25, 'High'),
            ('Rice', 'Kharif', 'Clay', 20, 35, 'High'),
            ('Tomato', 'Zaid', 'Sandy Loam', 15, 30, 'Medium'),
            ('Potato', 'Rabi', 'Sandy', 15, 20, 'High'),
            ('Onion', 'Rabi', 'Loamy', 15, 30, 'Medium'),
            ('Cotton', 'Kharif', 'Black', 21, 30, 'High'),
            ('Sugarcane', 'Kharif', 'Loamy', 20, 35, 'High'),
            ('Soybean', 'Kharif', 'Loamy', 20, 30, 'High'),
            ('Corn', 'Kharif', 'Loamy', 21, 27, 'High'),
            ('Cabbage', 'Rabi', 'Sandy Loam', 15, 25, 'Medium')
        ]
        for r in rules:
            c.execute("INSERT INTO crop_recommendation_rules (crop_name, ideal_season, ideal_soil, min_temp, max_temp, market_demand) VALUES (?, ?, ?, ?, ?, ?)", r)
    
    conn.commit()
    conn.close()

# Database helper functions
def get_db():
    conn = sqlite3.connect('farm2market.db')
    conn.row_factory = sqlite3.Row
    return conn

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/prices')
def prices():
    return render_template('prices.html')

@app.route('/sell')
def sell():
    return render_template('sell.html')

@app.route('/buy')
def buy():
    return render_template('buy.html')

@app.route('/admin')
def admin():
    if 'admin_logged_in' not in session:
        return redirect(url_for('admin_login'))
    return render_template('admin.html')

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        conn = get_db()
        admin = conn.execute('SELECT * FROM admin_users WHERE username = ?', 
                           (username,)).fetchone()
        conn.close()
        
        if admin and check_password_hash(admin['password_hash'], password):
            session['admin_logged_in'] = True
            session['admin_username'] = username
            return jsonify({'success': True})
        else:
            return jsonify({'success': False, 'message': 'Invalid credentials'})
    
    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    session.pop('admin_username', None)
    return redirect(url_for('index'))

# API Routes
@app.route('/api/crops')
def get_crops():
    conn = get_db()
    
    # Filter and sort support
    search = request.args.get('q', '').lower()
    sort_by = request.args.get('sort', 'newest')
    
    query = 'SELECT * FROM crop_prices WHERE 1=1'
    params = []
    
    if search:
        query += ' AND (LOWER(crop_name) LIKE ? OR LOWER(crop_name_hindi) LIKE ?)'
        params.extend([f'%{search}%', f'%{search}%'])
        
    if sort_by == 'price_low':
        query += ' ORDER BY local_rate ASC'
    elif sort_by == 'price_high':
        query += ' ORDER BY local_rate DESC'
    else:
        query += ' ORDER BY crop_name ASC'

    crops = conn.execute(query, params).fetchall()
    conn.close()
    
    crops_list = []
    for crop in crops:
        crops_list.append({
            'id': crop['id'],
            'crop_name': crop['crop_name'],
            'crop_name_hindi': crop['crop_name_hindi'],
            'local_rate': crop['local_rate'],
            'commercial_rate': crop['commercial_rate'],
            'industrial_rate': crop['industrial_rate'],
            'unit': crop['unit'],
            'last_updated': crop['last_updated']
        })
    
    return jsonify(crops_list)

@app.route('/api/crop/<int:crop_id>')
def get_crop(crop_id):
    conn = get_db()
    crop = conn.execute('SELECT * FROM crop_prices WHERE id = ?', (crop_id,)).fetchone()
    conn.close()
    
    if crop:
        return jsonify({
            'id': crop['id'],
            'crop_name': crop['crop_name'],
            'crop_name_hindi': crop['crop_name_hindi'],
            'local_rate': crop['local_rate'],
            'commercial_rate': crop['commercial_rate'],
            'industrial_rate': crop['industrial_rate'],
            'unit': crop['unit'],
            'last_updated': crop['last_updated']
        })
    return jsonify({'error': 'Crop not found'}), 404

@app.route('/api/listings', methods=['GET', 'POST'])
def listings():
    if request.method == 'POST':
        data = request.get_json()
        
        conn = get_db()
        conn.execute('''INSERT INTO farmer_listings 
                       (farmer_name, crop_name, quantity, quantity_unit, 
                        expected_price, location, phone)
                       VALUES (?, ?, ?, ?, ?, ?, ?)''',
                    (data['farmer_name'], data['crop_name'], data['quantity'],
                     data.get('quantity_unit', 'kg'), data['expected_price'],
                     data['location'], data['phone']))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Listing created successfully'})
    
    else:
        conn = get_db()
        listings = conn.execute('''SELECT * FROM farmer_listings 
                                  WHERE status = "active" 
                                  ORDER BY created_at DESC''').fetchall()
        conn.close()
        
        listings_list = []
        for listing in listings:
            listings_list.append({
                'id': listing['id'],
                'farmer_name': listing['farmer_name'],
                'crop_name': listing['crop_name'],
                'quantity': listing['quantity'],
                'quantity_unit': listing['quantity_unit'],
                'expected_price': listing['expected_price'],
                'location': listing['location'],
                'phone': listing['phone'],
                'created_at': listing['created_at']
            })
        
        return jsonify(listings_list)

@app.route('/api/admin/update-price', methods=['POST'])
def update_price():
    if 'admin_logged_in' not in session:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    
    data = request.get_json()
    
    conn = get_db()
    conn.execute('''UPDATE crop_prices 
                   SET local_rate = ?, commercial_rate = ?, industrial_rate = ?,
                       last_updated = CURRENT_TIMESTAMP
                   WHERE id = ?''',
                (data['local_rate'], data['commercial_rate'], 
                 data['industrial_rate'], data['crop_id']))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'message': 'Price updated successfully'})

@app.route('/api/admin/delete-listing/<int:listing_id>', methods=['DELETE'])
def delete_listing(listing_id):
    if 'admin_logged_in' not in session:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    
    conn = get_db()
    conn.execute('UPDATE farmer_listings SET status = "deleted" WHERE id = ?', 
                (listing_id,))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'message': 'Listing deleted successfully'})

@app.route('/api/admin/add-crop', methods=['POST'])
def add_crop():
    if 'admin_logged_in' not in session:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    
    data = request.get_json()
    
    conn = get_db()
    conn.execute('''INSERT INTO crop_prices 
                   (crop_name, crop_name_hindi, local_rate, commercial_rate, industrial_rate)
                   VALUES (?, ?, ?, ?, ?)''',
                (data['crop_name'], data['crop_name_hindi'], 
                 data['local_rate'], data['commercial_rate'], data['industrial_rate']))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'message': 'Crop added successfully'})

# --- New Features Endpoints ---

def get_local_recommendations(season, soil, temp):
    try:
        conn = get_db()
        rules = conn.execute('SELECT * FROM crop_recommendation_rules').fetchall()
        conn.close()
        
        temp_val = float(temp) if temp else 25.0
        recommendations = []
        for r in rules:
            score = 0
            reasons = []
            if r['ideal_season'] and r['ideal_season'].lower() == season.lower():
                score += 40
                reasons.append("Perfect season match.")
            if r['ideal_soil'] and soil.lower() in r['ideal_soil'].lower():
                score += 40
                reasons.append("Ideal soil type.")
            if r['min_temp'] <= temp_val <= r['max_temp']:
                score += 20
                reasons.append("Optimal temperature range.")
                
            if score >= 40:
                recommendations.append({
                    'crop_name': r['crop_name'],
                    'confidence': score,
                    'reason': " ".join(reasons) or "Suitable conditions (Local Rule)."
                })
        
        recommendations.sort(key=lambda x: x['confidence'], reverse=True)
        return recommendations[:3]
    except Exception as e:
        print(f"Local Fallback Error: {e}")
        return []

@app.route('/api/recommend-crop', methods=['POST'])
def recommend_crop():
    data = request.get_json()
    season = data.get('season', 'Rabi')
    soil = data.get('soil_type', 'Loamy')
    temp = data.get('temperature', 25)
    
    prompt = f"""You are an expert agronomist. 
A farmer in India has the following conditions:
- Season: {season}
- Soil Type: {soil}
- Temperature: {temp}°C

Recommend 3 suitable crops. You MUST reply ONLY with valid JSON matching this exact structure:
{{"recommendations": [{{"crop_name": "Crop Name", "confidence": 95, "reason": "Short 1 sentence explanation"}}]}}
Do not include any markdown formatting like ```json.
"""
    
    try:
        # PRIMARY: Llama 3.1 8B AI
        response = requests.post(
            "https://integrate.api.nvidia.com/v1/chat/completions",
            headers={
                "Authorization": "Bearer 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",
                "Content-Type": "application/json"
            },
            json={
                "model": "meta/llama-3.1-8b-instruct",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.1,
                "max_tokens": 512
            },
            timeout=10 # Faster timeout for Llama 8B
        )
        response.raise_for_status()
        result_text = response.json()['choices'][0]['message']['content'].strip()
        
        if "```json" in result_text:
            result_text = result_text.split("```json")[1].split("```")[0]
        elif "```" in result_text:
            result_text = result_text.split("```")[1].split("```")[0]
            
        result_json = json.loads(result_text.strip())
        return jsonify(result_json)
        
    except Exception as e:
        print(f"AI API Failed (using fallback): {e}")
        # FALLBACK: Local Rule-Based Engine
        fallback_results = get_local_recommendations(season, soil, temp)
        return jsonify({'recommendations': fallback_results})

@app.route('/api/ratings/<int:crop_id>', methods=['GET', 'POST'])
def crop_ratings(crop_id):
    conn = get_db()
    if request.method == 'POST':
        data = request.get_json()
        user_id = data.get('user_id', 'anonymous')
        rating = int(data.get('rating', 0))
        review_text = data.get('review_text', '')
        
        try:
            conn.execute('''INSERT OR REPLACE INTO crop_ratings 
                           (crop_id, user_id, rating, review_text) 
                           VALUES (?, ?, ?, ?)''', 
                         (crop_id, user_id, rating, review_text))
            conn.commit()
            success = True
        except Exception as e:
            success = False
        finally:
            conn.close()
        return jsonify({'success': success})
    else:
        ratings = conn.execute('SELECT rating, review_text, created_at FROM crop_ratings WHERE crop_id = ? ORDER BY created_at DESC', (crop_id,)).fetchall()
        
        avg_query = conn.execute('SELECT AVG(rating) as avg, COUNT(*) as count FROM crop_ratings WHERE crop_id = ?', (crop_id,)).fetchone()
        
        # Calculate distribution
        dist = {1:0, 2:0, 3:0, 4:0, 5:0}
        for r in ratings:
            dist[r['rating']] += 1
            
        conn.close()
        return jsonify({
            'average': round(avg_query['avg'] or 0, 1),
            'total': avg_query['count'],
            'distribution': list(dist.values()),
            'reviews': [dict(r) for r in ratings]
        })

@app.route('/api/predictions/<int:crop_id>')
def price_predictions(crop_id):
    # Mock prediction and historical data for now
    conn = get_db()
    crop = conn.execute('SELECT local_rate FROM crop_prices WHERE id = ?', (crop_id,)).fetchone()
    conn.close()
    
    current_price = crop['local_rate'] if crop else 0
    # Simulate historical data
    import random
    historical = []
    for i in range(30, 0, -1):
        historical.append({
            'date': f"Day -{i}",
            'price': max(1, current_price + random.uniform(-5, 5))
        })
        
    predicted_price = current_price * random.uniform(0.95, 1.15)
    return jsonify({
        'predicted_price': round(predicted_price, 2),
        'historical': historical
    })

@app.route('/api/admin/analytics')
def admin_analytics():
    if 'admin_logged_in' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
        
    conn = get_db()
    listings = conn.execute('SELECT crop_name, expected_price, quantity, status FROM farmer_listings').fetchall()
    conn.close()
    
    total_sales = sum([l['expected_price'] * l['quantity'] for l in listings])
    
    # top crops by volume
    crop_volume = {}
    for l in listings:
        crop_volume[l['crop_name']] = crop_volume.get(l['crop_name'], 0) + l['quantity']
        
    top_crops = [{'name': k, 'volume': v} for k, v in sorted(crop_volume.items(), key=lambda item: item[1], reverse=True)[:5]]
    
    return jsonify({
        'totalSales': total_sales,
        'activeListings': len([l for l in listings if l['status'] == 'active']),
        'topCrops': top_crops
    })

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5001)
