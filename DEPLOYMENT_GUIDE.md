# 🌐 Farm2Market - Deployment Guide

## Deploy Your Website Online (Free Options)

---

## 🚀 Option 1: Ngrok (Instant, Temporary URL)

**Best for:** Quick testing, sharing with friends temporarily  
**Duration:** Temporary (until you close it)  
**Setup Time:** 2 minutes  

### Steps:

1. **Sign up for free ngrok account:**
   - Go to: https://ngrok.com/
   - Click "Sign up" (it's FREE)
   - Verify your email

2. **Get your authtoken:**
   - After login, go to: https://dashboard.ngrok.com/get-started/your-authtoken
   - Copy your authtoken

3. **Configure ngrok:**
   ```bash
   ngrok config add-authtoken YOUR_TOKEN_HERE
   ```

4. **Run ngrok** (while your Flask server is running):
   ```bash
   ngrok http 5000
   ```

5. **Share the URL:**
   - Ngrok will give you a URL like: `https://abc123.ngrok-free.app`
   - Share this URL with anyone!
   - They can access your website from anywhere

**Pros:**
- ✅ Instant setup
- ✅ HTTPS included
- ✅ Perfect for testing

**Cons:**
- ❌ URL changes each time you restart
- ❌ Only works while your computer is on
- ❌ Free tier has session limits

---

## 🌟 Option 2: Render (Free Permanent Hosting)

**Best for:** Production website, permanent URL  
**Duration:** Forever (free tier)  
**Setup Time:** 10-15 minutes  

### Steps:

#### Step 1: Prepare your project for deployment

1. **Create a Procfile:**
   ```bash
   cd /Users/abhinavprakash/Desktop/test
   echo "web: gunicorn app:app" > Procfile
   ```

2. **Update requirements.txt:**
   Add gunicorn to your requirements:
   ```
   Flask==3.0.0
   Flask-CORS==4.0.0
   Werkzeug==3.0.1
   gunicorn==21.2.0
   ```

3. **Update app.py** (change the last line):
   ```python
   if __name__ == '__main__':
       port = int(os.environ.get('PORT', 5000))
       app.run(host='0.0.0.0', port=port, debug=False)
   ```

#### Step 2: Push to GitHub

1. **Initialize git:**
   ```bash
   cd /Users/abhinavprakash/Desktop/test
   git init
   git add .
   git commit -m "Initial commit - Farm2Market"
   ```

2. **Create GitHub repository:**
   - Go to: https://github.com/new
   - Create a new repository (name it: farm2market)
   - Don't initialize with README

3. **Push to GitHub:**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/farm2market.git
   git branch -M main
   git push -u origin main
   ```

#### Step 3: Deploy on Render

1. **Go to Render:**
   - Visit: https://render.com/
   - Sign up with your GitHub account (FREE)

2. **Create Web Service:**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select "farm2market" repository

3. **Configure:**
   - **Name:** farm2market
   - **Region:** Choose closest to you
   - **Branch:** main
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance Type:** Free

4. **Deploy:**
   - Click "Create Web Service"
   - Wait 5-10 minutes for deployment
   - You'll get a URL like: `https://farm2market.onrender.com`

**Pros:**
- ✅ Free forever
- ✅ Permanent URL
- ✅ SSL/HTTPS included
- ✅ Auto-deploys when you push to GitHub
- ✅ Professional

**Cons:**
- ❌ Free tier sleeps after 15 min of inactivity (first request takes ~30 seconds)

---

## 🐍 Option 3: PythonAnywhere (Free, Always On)

**Best for:** Python apps, beginner-friendly  
**Duration:** Forever (free tier)  
**Setup Time:** 10 minutes  

### Steps:

1. **Sign up:**
   - Go to: https://www.pythonanywhere.com/
   - Click "Start running Python online for free"
   - Create a free account

2. **Upload your files:**
   - Click "Files" tab
   - Create folder: `/home/yourusername/farm2market`
   - Upload all your files

3. **Install dependencies:**
   - Click "Consoles" tab
   - Start a Bash console
   ```bash
   cd farm2market
   pip3.10 install --user -r requirements.txt
   ```

4. **Create Web App:**
   - Click "Web" tab
   - "Add a new web app"
   - Choose "Manual configuration"
   - Select "Python 3.10"

5. **Configure WSGI file:**
   - Edit the WSGI configuration file
   - Replace content with:
   ```python
   import sys
   path = '/home/yourusername/farm2market'
   if path not in sys.path:
       sys.path.append(path)

   from app import app as application
   ```

6. **Reload:**
   - Click "Reload" button
   - Your site will be live at: `https://yourusername.pythonanywhere.com`

**Pros:**
- ✅ Free forever
- ✅ Always on (no sleep)
- ✅ Easy to use
- ✅ Great for Python

**Cons:**
- ❌ Limited CPU/bandwidth on free tier
- ❌ Custom domain requires paid plan

---

## ⚡ Option 4: Railway (Easy Deployment)

**Best for:** Quick deployment from GitHub  
**Duration:** Free tier ($5 credit/month)  
**Setup Time:** 5 minutes  

### Steps:

1. **Push to GitHub** (see Render instructions above)

2. **Go to Railway:**
   - Visit: https://railway.app/
   - Sign in with GitHub

3. **Deploy:**
   - Click "New Project"
   - "Deploy from GitHub repo"
   - Select your farm2market repo
   - Railway auto-detects and deploys
   - You get a URL like: `https://farm2market.up.railway.app`

**Pros:**
- ✅ Extremely easy
- ✅ Fast deployment
- ✅ No sleep mode

**Cons:**
- ❌ Free tier limited to $5/month credit
- ❌ May need to add card (no charge if under limit)

---

## 🎯 My Recommendation

### For Right Now (Testing):
**Use Ngrok** - You can have it online in 2 minutes!

### For Production (Permanent):
**Use Render** - Best free option with permanent URL

### For Simplicity:
**Use PythonAnywhere** - Easiest for beginners, no sleep mode

---

## 📝 Quick Start Commands

### For Ngrok (Instant):
```bash
# 1. Get authtoken from https://ngrok.com
ngrok config add-authtoken YOUR_TOKEN_HERE

# 2. Make sure Flask is running (already is!)
# 3. Open new terminal and run:
ngrok http 5000

# You'll get a URL - share it!
```

### For Render (Production):
```bash
# 1. Add gunicorn to requirements
echo "gunicorn==21.2.0" >> requirements.txt

# 2. Create Procfile
echo "web: gunicorn app:app" > Procfile

# 3. Update app.py last line
# (See detailed instructions above)

# 4. Push to GitHub
git init
git add .
git commit -m "Deploy Farm2Market"
# Then follow GitHub + Render steps above
```

---

## 🔒 Important Notes

1. **Database:** Your SQLite database will reset on Render/Railway restarts. For production, consider:
   - PostgreSQL (Render offers free tier)
   - MySQL
   - Or keep SQLite for testing

2. **Secret Key:** Change the secret key in `app.py`:
   ```python
   app.secret_key = os.environ.get('SECRET_KEY', 'your-random-secret-key-here')
   ```

3. **Admin Password:** Make sure to change admin password for production!

---

## 🆘 Need Help?

**Which option should I use?**

- 🏃‍♂️ **Want it online NOW?** → Use Ngrok
- 🌐 **Want permanent free hosting?** → Use Render
- 🎓 **First time deploying?** → Use PythonAnywhere
- ⚡ **Want fastest setup?** → Use Railway

I can help you with any of these! Just let me know which one you'd like to use.

---

**Ready to deploy? Tell me which option you prefer and I'll guide you through it!** 🚀
