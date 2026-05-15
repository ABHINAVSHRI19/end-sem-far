// Farm2Market - Main JavaScript
// Bilingual Support (English & Hindi)

let currentLang = 'en';

// Translation object
const translations = {
    en: {
        // Navigation
        navHome: 'Home',
        navPrices: 'Prices',
        navSell: 'Sell Crop',
        navBuy: 'Buy from Farmers',
        navAdmin: 'Admin',
        langBtn: 'हिंदी',
        
        // Home page
        logoText: 'Farm2Market',
        heroTitle: 'Welcome to Farm2Market',
        heroSubtitle: 'Connect Directly with Buyers. Get Fair Prices. Remove Middlemen.',
        heroSellBtn: '🌱 Sell Your Crop',
        heroBuyBtn: '🛒 Buy Fresh from Farmers',
        
        statCrops: 'Crops Listed',
        statFarmers: 'Active Farmers',
        statDirect: 'Direct Connection',
        statFair: 'Fair Prices',
        
        todayPricesTitle: "Today's Crop Prices",
        todayPricesSubtitle: 'Updated market rates across different categories',
        viewAllPricesBtn: 'View All Crop Prices →',
        
        featuredFarmersTitle: 'Featured Farmer Listings',
        featuredFarmersSubtitle: 'Fresh crops available directly from farmers',
        viewAllListingsBtn: 'View All Listings →',
        
        howItWorksTitle: 'How It Works',
        howItWorksSubtitle: 'Simple steps to connect farmers and buyers',
        step1Title: 'Check Prices',
        step1Desc: 'View real-time market rates for all crops across different buyer categories',
        step2Title: 'List Your Crop',
        step2Desc: 'Farmers can easily list their crops with quantity, price, and location',
        step3Title: 'Connect Directly',
        step3Desc: 'Buyers contact farmers directly - no middlemen, no extra charges',
        
        footerText: '© 2026 Farm2Market. Empowering Farmers. Connecting Communities.',
        
        // Prices page
        pricesPageTitle: 'All Crop Prices',
        pricesPageSubtitle: 'Live market rates updated daily',
        searchPlaceholder: 'Search crops...',
        localMarket: 'Local Market',
        commercialTrader: 'Commercial Trader',
        industrialBuyer: 'Industrial Buyer',
        perKg: '/kg',
        perQuintal: '/quintal',
        perTon: '/ton',
        
        // Sell page
        sellPageTitle: 'List Your Crop for Sale',
        sellPageSubtitle: 'Reach buyers directly and get fair prices for your produce',
        farmerName: 'Farmer Name',
        farmerNamePlaceholder: 'Enter your full name',
        cropName: 'Crop Name',
        cropNamePlaceholder: 'e.g., Wheat, Rice, Tomato',
        quantity: 'Quantity',
        quantityPlaceholder: 'Enter quantity',
        quantityUnit: 'Unit',
        expectedPrice: 'Expected Price (per kg)',
        expectedPricePlaceholder: 'Enter your expected price',
        location: 'Location',
        locationPlaceholder: 'Village, District, State',
        phoneNumber: 'Phone Number',
        phonePlaceholder: '10-digit mobile number',
        submitListing: 'Submit Listing',
        listingSuccess: 'Your crop has been listed successfully! Buyers can now contact you.',
        listingError: 'Failed to submit listing. Please try again.',
        
        // Buy page
        buyPageTitle: 'Buy Fresh from Farmers',
        buyPageSubtitle: 'Direct connection with farmers - no middlemen',
        noListings: 'No listings available yet. Check back soon!',
        available: 'Available',
        farmer: 'Farmer',
        price: 'Price',
        callFarmer: 'Call Farmer',
        
        // Admin page
        adminPageTitle: 'Admin Dashboard',
        adminPageSubtitle: 'Manage crop prices and farmer listings',
        managePrices: 'Manage Crop Prices',
        manageListings: 'Manage Farmer Listings',
        cropNameLabel: 'Crop',
        localRate: 'Local Rate',
        commercialRate: 'Commercial Rate',
        industrialRate: 'Industrial Rate',
        actions: 'Actions',
        updateBtn: 'Update',
        deleteBtn: 'Delete',
        addNewCrop: 'Add New Crop',
        cropNameEn: 'Crop Name (English)',
        cropNameHi: 'Crop Name (Hindi)',
        addCropBtn: 'Add Crop',
        logoutBtn: 'Logout',
        
        // Admin login
        adminLoginTitle: 'Admin Login',
        adminLoginSubtitle: 'Enter credentials to access admin panel',
        username: 'Username',
        usernamePlaceholder: 'Enter username',
        password: 'Password',
        passwordPlaceholder: 'Enter password',
        loginBtn: 'Login',
        defaultCredentials: 'Default: username: admin, password: admin123',
        invalidCredentials: 'Invalid username or password',
        
        // Common
        kg: 'kg',
        quintal: 'quintal',
        ton: 'ton',
        rupee: '₹',
        
        // New Features
        smartSuggestionsTitle: 'AI Smart Crop Suggestions',
        smartSuggestionsSubtitle: 'Get instant, data-driven crop recommendations for your farm\'s unique conditions.',
        seasonLabel: 'Season',
        soilTypeLabel: 'Soil Type',
        tempLabel: 'Avg Temp (°C)',
        getRecBtn: 'Get AI Recommendations',
        predictBtn: 'Predict Price',
        profitCalcTitle: 'Profit Calculator (Optional)',
        investmentLabel: 'Investment Cost (₹)',
        fertilizerLabel: 'Fertilizer Cost (₹)',
        laborLabel: 'Labor Cost (₹)',
        transportLabel: 'Transport Cost (₹)'
    },
    hi: {
        // Navigation
        navHome: 'होम',
        navPrices: 'कीमत',
        navSell: 'फसल बेचें',
        navBuy: 'किसानों से खरीदें',
        navAdmin: 'एडमिन',
        langBtn: 'English',
        
        // Home page
        logoText: 'Farm2Market',
        heroTitle: 'Farm2Market में आपका स्वागत है',
        heroSubtitle: 'सीधे खरीदारों से जुड़ें। उचित मूल्य पाएं। बिचौलियों को हटाएं।',
        heroSellBtn: '🌱 अपनी फसल बेचें',
        heroBuyBtn: '🛒 किसानों से ताज़ा खरीदें',
        
        statCrops: 'सूचीबद्ध फसलें',
        statFarmers: 'सक्रिय किसान',
        statDirect: 'सीधा संपर्क',
        statFair: 'उचित मूल्य',
        
        todayPricesTitle: 'आज की फसल की कीमतें',
        todayPricesSubtitle: 'विभिन्न श्रेणियों में अद्यतन बाजार दरें',
        viewAllPricesBtn: 'सभी फसल की कीमतें देखें →',
        
        featuredFarmersTitle: 'चुनिंदा किसान सूचियां',
        featuredFarmersSubtitle: 'सीधे किसानों से ताज़ी फसलें उपलब्ध',
        viewAllListingsBtn: 'सभी सूचियां देखें →',
        
        howItWorksTitle: 'यह कैसे काम करता है',
        howItWorksSubtitle: 'किसानों और खरीदारों को जोड़ने के सरल कदम',
        step1Title: 'कीमतें जांचें',
        step1Desc: 'विभिन्न खरीदार श्रेणियों में सभी फसलों के लिए वास्तविक समय बाजार दरें देखें',
        step2Title: 'अपनी फसल सूचीबद्ध करें',
        step2Desc: 'किसान आसानी से मात्रा, कीमत और स्थान के साथ अपनी फसलें सूचीबद्ध कर सकते हैं',
        step3Title: 'सीधे जुड़ें',
        step3Desc: 'खरीदार सीधे किसानों से संपर्क करते हैं - कोई बिचौलिया नहीं, कोई अतिरिक्त शुल्क नहीं',
        
        footerText: '© 2026 Farm2Market. किसानों को सशक्त बनाना। समुदायों को जोड़ना।',
        
        // Prices page
        pricesPageTitle: 'सभी फसल की कीमतें',
        pricesPageSubtitle: 'लाइव बाजार दरें दैनिक अद्यतन',
        searchPlaceholder: 'फसलें खोजें...',
        localMarket: 'स्थानीय बाज़ार',
        commercialTrader: 'व्यापारिक दर',
        industrialBuyer: 'औद्योगिक दर',
        perKg: '/किग्रा',
        perQuintal: '/क्विंटल',
        perTon: '/टन',
        
        // Sell page
        sellPageTitle: 'बिक्री के लिए अपनी फसल सूचीबद्ध करें',
        sellPageSubtitle: 'सीधे खरीदारों तक पहुंचें और अपनी उपज के लिए उचित मूल्य प्राप्त करें',
        farmerName: 'किसान का नाम',
        farmerNamePlaceholder: 'अपना पूरा नाम दर्ज करें',
        cropName: 'फसल का नाम',
        cropNamePlaceholder: 'उदा., गेहूं, चावल, टमाटर',
        quantity: 'मात्रा',
        quantityPlaceholder: 'मात्रा दर्ज करें',
        quantityUnit: 'इकाई',
        expectedPrice: 'अपेक्षित मूल्य (प्रति किग्रा)',
        expectedPricePlaceholder: 'अपनी अपेक्षित कीमत दर्ज करें',
        location: 'स्थान',
        locationPlaceholder: 'गाँव, जिला, राज्य',
        phoneNumber: 'फोन नंबर',
        phonePlaceholder: '10 अंकों का मोबाइल नंबर',
        submitListing: 'सूची जमा करें',
        listingSuccess: 'आपकी फसल सफलतापूर्वक सूचीबद्ध हो गई है! खरीदार अब आपसे संपर्क कर सकते हैं।',
        listingError: 'सूची जमा करने में विफल। कृपया पुन: प्रयास करें।',
        
        // Buy page
        buyPageTitle: 'किसानों से ताज़ा खरीदें',
        buyPageSubtitle: 'किसानों के साथ सीधा संपर्क - कोई बिचौलिया नहीं',
        noListings: 'अभी तक कोई सूची उपलब्ध नहीं है। जल्द ही वापस जांचें!',
        available: 'उपलब्ध',
        farmer: 'किसान',
        price: 'कीमत',
        callFarmer: 'किसान को कॉल करें',
        
        // Admin page
        adminPageTitle: 'एडमिन डैशबोर्ड',
        adminPageSubtitle: 'फसल की कीमतों और किसान सूचियों का प्रबंधन करें',
        managePrices: 'फसल की कीमतों का प्रबंधन',
        manageListings: 'किसान सूचियों का प्रबंधन',
        cropNameLabel: 'फसल',
        localRate: 'स्थानीय दर',
        commercialRate: 'व्यापारिक दर',
        industrialRate: 'औद्योगिक दर',
        actions: 'क्रियाएँ',
        updateBtn: 'अपडेट करें',
        deleteBtn: 'हटाएं',
        addNewCrop: 'नई फसल जोड़ें',
        cropNameEn: 'फसल का नाम (अंग्रेजी)',
        cropNameHi: 'फसल का नाम (हिंदी)',
        addCropBtn: 'फसल जोड़ें',
        logoutBtn: 'लॉगआउट',
        
        // Admin login
        adminLoginTitle: 'एडमिन लॉगिन',
        adminLoginSubtitle: 'एडमिन पैनल तक पहुंचने के लिए क्रेडेंशियल दर्ज करें',
        username: 'उपयोगकर्ता नाम',
        usernamePlaceholder: 'उपयोगकर्ता नाम दर्ज करें',
        password: 'पासवर्ड',
        passwordPlaceholder: 'पासवर्ड दर्ज करें',
        loginBtn: 'लॉगिन करें',
        defaultCredentials: 'डिफ़ॉल्ट: उपयोगकर्ता नाम: admin, पासवर्ड: admin123',
        invalidCredentials: 'अमान्य उपयोगकर्ता नाम या पासवर्ड',
        
        // Common
        kg: 'किग्रा',
        quintal: 'क्विंटल',
        ton: 'टन',
        rupee: '₹',
        
        // New Features
        smartSuggestionsTitle: 'AI स्मार्ट फसल सुझाव',
        smartSuggestionsSubtitle: 'अपनी खेती के लिए तुरंत, डेटा-संचालित फसल सुझाव प्राप्त करें।',
        seasonLabel: 'मौसम',
        soilTypeLabel: 'मिट्टी का प्रकार',
        tempLabel: 'औसत तापमान (°C)',
        getRecBtn: 'AI सुझाव प्राप्त करें',
        predictBtn: 'कीमत की भविष्यवाणी करें',
        profitCalcTitle: 'लाभ कैलकुलेटर (वैकल्पिक)',
        investmentLabel: 'निवेश लागत (₹)',
        fertilizerLabel: 'उर्वरक लागत (₹)',
        laborLabel: 'श्रम लागत (₹)',
        transportLabel: 'परिवहन लागत (₹)'
    }
};

// Toggle language function
function toggleLanguage() {
    currentLang = currentLang === 'en' ? 'hi' : 'en';
    updatePageLanguage();
    
    // Store preference
    localStorage.setItem('farm2market_lang', currentLang);
}

// Update all text elements on the page
function updatePageLanguage() {
    const lang = translations[currentLang];
    
    // Update all elements with IDs
    Object.keys(lang).forEach(key => {
        const element = document.getElementById(key);
        if (element) {
            if (element.tagName === 'INPUT' || element.tagName === 'TEXTAREA') {
                element.placeholder = lang[key];
            } else {
                // Preserve icons in text
                const icon = element.textContent.match(/[\u{1F300}-\u{1F9FF}]/u);
                if (icon) {
                    element.textContent = icon[0] + ' ' + lang[key].replace(/[\u{1F300}-\u{1F9FF}]/gu, '').trim();
                } else {
                    element.textContent = lang[key];
                }
            }
        }
    });
}

// Load language preference on page load
function loadLanguagePreference() {
    const savedLang = localStorage.getItem('farm2market_lang');
    if (savedLang) {
        currentLang = savedLang;
        updatePageLanguage();
    }
}

// Show alert message
function showAlert(message, type = 'success') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} fade-in`;
    alertDiv.textContent = message;
    
    // Insert at the top of the page
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        // Auto remove after 5 seconds
        setTimeout(() => {
            alertDiv.remove();
        }, 5000);
    }
}

// Format currency
function formatCurrency(amount) {
    return `₹${parseFloat(amount).toFixed(2)}`;
}

// Format date
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString(currentLang === 'en' ? 'en-IN' : 'hi-IN');
}

// Validate phone number
function validatePhone(phone) {
    const phoneRegex = /^[6-9]\d{9}$/;
    return phoneRegex.test(phone);
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    loadLanguagePreference();
});

// Export for use in other pages
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        currentLang,
        translations,
        toggleLanguage,
        updatePageLanguage,
        showAlert,
        formatCurrency,
        formatDate,
        validatePhone
    };
}
