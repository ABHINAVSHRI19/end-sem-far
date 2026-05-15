# Farm2Market - Direct Farmer to Buyer Platform

A modern, farmer-friendly website that helps farmers sell their crops directly to buyers without middlemen. Built with Flask (Python) backend and vanilla HTML/CSS/JavaScript frontend.

## 🌟 Features

### 1. **Crop Price Dashboard**
- View real-time prices for multiple crops
- Three pricing categories:
  - Local Market Rate
  - Commercial Trader Rate
  - Industrial Buyer Rate
- Prices displayed in kg, quintal, and ton
- Search functionality
- Bilingual support (English & Hindi)

### 2. **Farmer Sell Section**
- Easy-to-use listing form
- Upload crop details:
  - Crop name
  - Quantity and unit
  - Expected price
  - Location
  - Phone number
- Price suggestions based on market rates
- Mobile-friendly interface

### 3. **Buyer Section**
- Browse all farmer listings
- Search and filter by crop or location
- Sort by price, quantity, or date
- Direct contact with farmers via phone
- No middlemen involvement

### 4. **Admin Panel**
- Secure login system
  - Default credentials:
    - **Username:** admin
    - **Password:** admin123
- Manage crop prices
  - Update local, commercial, and industrial rates
  - Add new crops
- Manage farmer listings
  - View all listings
  - Remove fake/spam listings
- Real-time price updates

### 5. **Design Features**
- **Large text and buttons** - Easy to read and use
- **Simple navigation** - Farmer-friendly
- **Bilingual** - Full English and Hindi support
- **Mobile responsive** - Works on all devices
- **Modern & clean** - Professional appearance
- **Accessible** - Color-blind friendly

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. **Navigate to the project directory:**
   ```bash
   cd /Users/abhinavprakash/Desktop/test
   ```

2. **Install dependencies** (Already done):
   ```bash
   pip3 install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python3 app.py
   ```

4. **Open your browser and visit:**
   ```
   http://127.0.0.1:5000
   ```

## 📁 Project Structure

```
Farm2Market/
├── app.py                      # Flask backend application
├── farm2market.db              # SQLite database (auto-created)
├── requirements.txt            # Python dependencies
├── templates/                  # HTML templates
│   ├── index.html             # Home page
│   ├── prices.html            # Crop prices page
│   ├── sell.html              # Farmer sell page
│   ├── buy.html               # Buyer page
│   ├── admin_login.html       # Admin login
│   └── admin.html             # Admin dashboard
└── static/                     # Static assets
    ├── css/
    │   └── style.css          # Main stylesheet
    └── js/
        └── main.js            # JavaScript with bilingual support
```

## 🎯 Usage

### For Farmers:

1. **Check Current Prices:**
   - Go to "Prices" page
   - Search for your crop
   - View market rates across different buyer types

2. **List Your Crop:**
   - Click "Sell Crop"
   - Fill in your details
   - Submit the listing
   - Buyers will contact you directly

### For Buyers:

1. **Browse Listings:**
   - Go to "Buy from Farmers"
   - Search by crop or location
   - Sort by price or quantity

2. **Contact Farmers:**
   - Click "Call Farmer" on any listing
   - Discuss directly with the farmer
   - Negotiate and purchase

### For Admins:

1. **Login:**
   - Go to Admin panel
   - Use credentials: `admin` / `admin123`

2. **Update Prices:**
   - Click "Edit" on any crop
   - Update local, commercial, and industrial rates
   - Save changes

3. **Add New Crop:**
   - Fill in crop name (English & Hindi)
   - Enter all three price rates
   - Submit

4. **Manage Listings:**
   - View all farmer listings
   - Delete spam or fake listings

## 🌐 API Endpoints

### Public Endpoints:
- `GET /api/crops` - Get all crop prices
- `GET /api/crop/<id>` - Get specific crop details
- `GET /api/listings` - Get all farmer listings
- `POST /api/listings` - Create new listing

### Admin Endpoints (Authentication Required):
- `POST /api/admin/update-price` - Update crop prices
- `POST /api/admin/add-crop` - Add new crop
- `DELETE /api/admin/delete-listing/<id>` - Delete listing

## 🎨 Design Highlights

- **Color Scheme:**
  - Primary Green: #2ecc71 (Trust, Agriculture)
  - Orange: #f39c12 (Energy, Action)
  - Blue: #3498db (Professionalism)

- **Typography:**
  - Font: Inter (Google Fonts)
  - Large base size: 18px
  - Clear headings and labels

- **Accessibility:**
  - High contrast ratios
  - Large touch targets (minimum 44px)
  - Clear focus indicators
  - Semantic HTML

## 📊 Database Schema

### Tables:

**crop_prices**
- id (Primary Key)
- crop_name
- crop_name_hindi
- local_rate
- commercial_rate
- industrial_rate
- unit
- last_updated

**farmer_listings**
- id (Primary Key)
- farmer_name
- crop_name
- quantity
- quantity_unit
- expected_price
- location
- phone
- status
- created_at

**admin_users**
- id (Primary Key)
- username
- password_hash
- created_at

## 🔒 Security

- Admin passwords are hashed using Werkzeug security
- Session-based authentication
- CORS enabled for API access
- Input validation on all forms
- Phone number validation (10-digit Indian format)

## 🌍 Bilingual Support

The website supports:
- **English** - Default language
- **Hindi** - हिंदी

Toggle language using the button in the navigation bar. Language preference is saved in browser localStorage.

## 📱 Mobile Responsive

The website is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile phones
- All screen sizes

## 🛠️ Technology Stack

**Frontend:**
- HTML5
- CSS3 (Vanilla, no frameworks)
- JavaScript (ES6+)

**Backend:**
- Python 3
- Flask 3.0.0
- SQLite3 (Database)

**Libraries:**
- Flask-CORS (API access)
- Werkzeug (Security)

## 📝 Sample Data

The application comes pre-loaded with 10 crops:
- Wheat (गेहूं)
- Rice (चावल)
- Tomato (टमाटर)
- Potato (आलू)
- Onion (प्याज)
- Cotton (कपास)
- Sugarcane (गन्ना)
- Soybean (सोयाबीन)
- Corn (मक्का)
- Cabbage (पत्तागोभी)

## 🎯 Goals

1. **Empower Farmers:**
   - Get fair market prices
   - Direct access to buyers
   - Transparent pricing

2. **Help Buyers:**
   - Access fresh produce
   - Support local farmers
   - Save money

3. **Remove Middlemen:**
   - Direct farmer-buyer connection
   - No extra commissions
   - Fair trade

## 📞 Support

For any issues or questions:
- Check the FAQ section
- Contact administrator
- Report bugs via admin panel

## 📄 License

This project is open-source and available for educational and commercial use.

## 🙏 Acknowledgments

Built with the goal of empowering farmers and creating a fair agricultural marketplace in India.

---

**Farm2Market** - Empowering Farmers. Connecting Communities.
