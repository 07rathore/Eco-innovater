/**
 * Translation System for AgriTech GenAI Platform
 * Supports: English, Hindi, Bhojpuri, Maithili
 * Uses localStorage for persistence
 */

const translations = {
    en: {
        // Navigation
        navHome: "Home",
        navCrop: "Crop Advisory",
        navWeather: "Weather Alerts",
        navFertilizer: "Fertilizer Guide",
        navMarket: "Market Prices",
        navAlerts: "Alerts",
        navAbout: "About",
        
        // Common
        btnGetAdvice: "Get AI Advice",
        btnGetGuidance: "Get Guidance",
        btnGetInsights: "Get Insights",
        btnGetAlert: "Get Alert",
        btnTryAgain: "Try Again",
        btnStart: "Start Your Journey",
        loading: "Loading...",
        
        // Form Labels
        labelCropName: "Crop Name",
        labelLocation: "Location (State/District)",
        labelMonthSeason: "Month/Season",
        labelGrowthStage: "Growth Stage",
        labelMarketDistrict: "Market/District",
        
        // Placeholders
        placeholderCrop: "e.g., Wheat, Rice, Cotton",
        placeholderLocation: "e.g., Punjab, Haryana or Ludhiana, Punjab",
        placeholderMonthSeason: "e.g., January, Rabi, Kharif",
        placeholderMarket: "e.g., Ludhiana, Punjab or Delhi Mandi",
        
        // Page Titles
        titleHome: "AI-Powered Farming Intelligence",
        titleCrop: "AI Crop Advisory",
        titleWeather: "Weather-Based Alerts",
        titleFertilizer: "Fertilizer Guidance System",
        titleMarket: "Market Price Insights",
        titleAlerts: "Farmer Alert System",
        
        // Page Subtitles
        subtitleHome: "Empowering Indian Farmers with GenAI Technology",
        subtitleCrop: "Get personalized farming advice powered by Google Gemini AI",
        subtitleWeather: "AI-explained weather conditions with preventive farming advice",
        subtitleFertilizer: "AI-recommended fertilizer advice with dosage and timing guidance",
        subtitleMarket: "AI-explained price trends and selling strategy advice",
        subtitleAlerts: "Important alerts and notifications for farmers",
        
        // AI Response Language Selector
        aiLanguageLabel: "AI Response Language",
        aiLanguageEnglish: "English",
        aiLanguageHindi: "Hindi",
        aiLanguageBhojpuri: "Bhojpuri",
        aiLanguageMaithili: "Maithili",
        
        // Results
        aiGenerated: "AI Generated",
        disclaimer: "Disclaimer",
        disclaimerText: "This is an AI-generated advisory. Please consult local agricultural experts for critical decisions.",
        
        // Errors
        errorTitle: "Oops! Something went wrong",
        errorConnection: "Please check your connection and try again.",
        
        // Footer
        footerText: "© 2025 AgriTech GenAI Platform by eco-innovaters. Built for Indian Farmers.",
        footerDisclaimer: "AI-generated advisories are for guidance only. Consult local experts for critical decisions."
    },
    hi: {
        navHome: "होम",
        navCrop: "फसल सलाह",
        navWeather: "मौसम अलर्ट",
        navFertilizer: "उर्वरक गाइड",
        navMarket: "बाजार मूल्य",
        navAlerts: "अलर्ट",
        navAbout: "के बारे में",
        btnGetAdvice: "AI सलाह प्राप्त करें",
        btnGetGuidance: "मार्गदर्शन प्राप्त करें",
        btnGetInsights: "अंतर्दृष्टि प्राप्त करें",
        btnGetAlert: "अलर्ट प्राप्त करें",
        btnTryAgain: "पुनः प्रयास करें",
        btnStart: "अपनी यात्रा शुरू करें",
        loading: "लोड हो रहा है...",
        labelCropName: "फसल का नाम",
        labelLocation: "स्थान (राज्य/जिला)",
        labelMonthSeason: "महीना/मौसम",
        labelGrowthStage: "विकास चरण",
        labelMarketDistrict: "बाजार/जिला",
        placeholderCrop: "जैसे, गेहूं, चावल, कपास",
        placeholderLocation: "जैसे, पंजाब, हरियाणा या लुधियाना, पंजाब",
        placeholderMonthSeason: "जैसे, जनवरी, रबी, खरीफ",
        placeholderMarket: "जैसे, लुधियाना, पंजाब या दिल्ली मंडी",
        titleHome: "AI-संचालित कृषि बुद्धिमत्ता",
        titleCrop: "AI फसल सलाह",
        titleWeather: "मौसम-आधारित अलर्ट",
        titleFertilizer: "उर्वरक मार्गदर्शन प्रणाली",
        titleMarket: "बाजार मूल्य अंतर्दृष्टि",
        titleAlerts: "किसान अलर्ट प्रणाली",
        subtitleHome: "GenAI प्रौद्योगिकी के साथ भारतीय किसानों को सशक्त बनाना",
        subtitleCrop: "Google Gemini AI द्वारा संचालित व्यक्तिगत कृषि सलाह प्राप्त करें",
        subtitleWeather: "निवारक कृषि सलाह के साथ AI-समझाया मौसम की स्थिति",
        subtitleFertilizer: "खुराक और समय मार्गदर्शन के साथ AI-अनुशंसित उर्वरक सलाह",
        subtitleMarket: "AI-समझाया मूल्य रुझान और बिक्री रणनीति सलाह",
        subtitleAlerts: "किसानों के लिए महत्वपूर्ण अलर्ट और सूचनाएं",
        aiLanguageLabel: "AI प्रतिक्रिया भाषा",
        aiLanguageEnglish: "अंग्रेजी",
        aiLanguageHindi: "हिंदी",
        aiLanguageBhojpuri: "भोजपुरी",
        aiLanguageMaithili: "मैथिली",
        aiGenerated: "AI जेनरेटेड",
        disclaimer: "अस्वीकरण",
        disclaimerText: "यह एक AI-जेनरेटेड सलाह है। महत्वपूर्ण निर्णयों के लिए कृपया स्थानीय कृषि विशेषज्ञों से परामर्श करें।",
        errorTitle: "ओह! कुछ गलत हो गया",
        errorConnection: "कृपया अपना कनेक्शन जांचें और पुनः प्रयास करें।",
        footerText: "© 2025 AgriTech GenAI Platform by eco-innovaters. भारतीय किसानों के लिए निर्मित।",
        footerDisclaimer: "AI-जेनरेटेड सलाह केवल मार्गदर्शन के लिए हैं। महत्वपूर्ण निर्णयों के लिए स्थानीय विशेषज्ञों से परामर्श करें।"
    },
    bh: {
        navHome: "घर",
        navCrop: "फसल सलाह",
        navWeather: "मौसम अलर्ट",
        navFertilizer: "खाद गाइड",
        navMarket: "बाजार दाम",
        navAlerts: "अलर्ट",
        navAbout: "के बारे में",
        btnGetAdvice: "AI सलाह ले",
        btnGetGuidance: "मार्गदर्शन ले",
        btnGetInsights: "जानकारी ले",
        btnGetAlert: "अलर्ट ले",
        btnTryAgain: "फिर से कोशिश करीं",
        btnStart: "अपना सफर शुरू करीं",
        loading: "लोड हो रहा बा...",
        labelCropName: "फसल के नाम",
        labelLocation: "जगह (राज्य/जिला)",
        labelMonthSeason: "महीना/मौसम",
        labelGrowthStage: "बढ़त के चरण",
        labelMarketDistrict: "बाजार/जिला",
        placeholderCrop: "जइसे, गेहूं, धान, कपास",
        placeholderLocation: "जइसे, पंजाब, हरियाणा या लुधियाना, पंजाब",
        placeholderMonthSeason: "जइसे, जनवरी, रबी, खरीफ",
        placeholderMarket: "जइसे, लुधियाना, पंजाब या दिल्ली मंडी",
        titleHome: "AI-चालित खेती बुद्धि",
        titleCrop: "AI फसल सलाह",
        titleWeather: "मौसम-आधारित अलर्ट",
        titleFertilizer: "खाद मार्गदर्शन प्रणाली",
        titleMarket: "बाजार दाम जानकारी",
        titleAlerts: "किसान अलर्ट प्रणाली",
        subtitleHome: "GenAI टेक्नोलॉजी से भारतीय किसान के बल मिले",
        subtitleCrop: "Google Gemini AI से व्यक्तिगत खेती सलाह ले",
        subtitleWeather: "बचाव खेती सलाह के साथ AI-समझाइल मौसम हालत",
        subtitleFertilizer: "मात्रा आ समय मार्गदर्शन के साथ AI-सुझावल खाद सलाह",
        subtitleMarket: "AI-समझाइल दाम रुझान आ बिक्री रणनीति सलाह",
        subtitleAlerts: "किसान खातिर जरूरी अलर्ट आ सूचना",
        aiLanguageLabel: "AI जवाब भाषा",
        aiLanguageEnglish: "अंग्रेजी",
        aiLanguageHindi: "हिंदी",
        aiLanguageBhojpuri: "भोजपुरी",
        aiLanguageMaithili: "मैथिली",
        aiGenerated: "AI बनावल",
        disclaimer: "अस्वीकरण",
        disclaimerText: "ई एगो AI-बनावल सलाह बा। जरूरी फैसला खातिर कृपया स्थानीय कृषि विशेषज्ञ से बात करीं।",
        errorTitle: "अरे! कुछ गलत हो गइल",
        errorConnection: "कृपया अपना कनेक्शन जांचीं आ फिर से कोशिश करीं।",
        footerText: "© 2025 AgriTech GenAI Platform by eco-innovaters. भारतीय किसान खातिर बनावल गइल।",
        footerDisclaimer: "AI-बनावल सलाह सिर्फ मार्गदर्शन खातिर बा। जरूरी फैसला खातिर स्थानीय विशेषज्ञ से बात करीं।"
    },
    mt: {
        navHome: "घर",
        navCrop: "फसल सलाह",
        navWeather: "मौसम अलर्ट",
        navFertilizer: "खाद गाइड",
        navMarket: "बाजार दाम",
        navAlerts: "अलर्ट",
        navAbout: "के बारे में",
        btnGetAdvice: "AI सलाह ले",
        btnGetGuidance: "मार्गदर्शन ले",
        btnGetInsights: "जानकारी ले",
        btnGetAlert: "अलर्ट ले",
        btnTryAgain: "फेर कोशिश करू",
        btnStart: "अपन यात्रा शुरू करू",
        loading: "लोड हो रहल अछि...",
        labelCropName: "फसल के नाम",
        labelLocation: "जगह (राज्य/जिला)",
        labelMonthSeason: "महीना/मौसम",
        labelGrowthStage: "बढ़त के चरण",
        labelMarketDistrict: "बाजार/जिला",
        placeholderCrop: "जइसे, गेहूं, धान, कपास",
        placeholderLocation: "जइसे, पंजाब, हरियाणा या लुधियाना, पंजाब",
        placeholderMonthSeason: "जइसे, जनवरी, रबी, खरीफ",
        placeholderMarket: "जइसे, लुधियाना, पंजाब या दिल्ली मंडी",
        titleHome: "AI-चालित खेती बुद्धि",
        titleCrop: "AI फसल सलाह",
        titleWeather: "मौसम-आधारित अलर्ट",
        titleFertilizer: "खाद मार्गदर्शन प्रणाली",
        titleMarket: "बाजार दाम जानकारी",
        titleAlerts: "किसान अलर्ट प्रणाली",
        subtitleHome: "GenAI टेक्नोलॉजी सँ भारतीय किसान के बल मिलैत अछि",
        subtitleCrop: "Google Gemini AI सँ व्यक्तिगत खेती सलाह ले",
        subtitleWeather: "बचाव खेती सलाह के साथ AI-समझाइल मौसम हालत",
        subtitleFertilizer: "मात्रा आ समय मार्गदर्शन के साथ AI-सुझावल खाद सलाह",
        subtitleMarket: "AI-समझाइल दाम रुझान आ बिक्री रणनीति सलाह",
        subtitleAlerts: "किसान खातिर जरूरी अलर्ट आ सूचना",
        aiLanguageLabel: "AI जवाब भाषा",
        aiLanguageEnglish: "अंग्रेजी",
        aiLanguageHindi: "हिंदी",
        aiLanguageBhojpuri: "भोजपुरी",
        aiLanguageMaithili: "मैथिली",
        aiGenerated: "AI बनावल",
        disclaimer: "अस्वीकरण",
        disclaimerText: "ई एगो AI-बनावल सलाह अछि। जरूरी फैसला खातिर कृपया स्थानीय कृषि विशेषज्ञ सँ बात करू।",
        errorTitle: "अरे! किछु गलत हो गेल",
        errorConnection: "कृपया अपन कनेक्शन जांचू आ फेर कोशिश करू।",
        footerText: "© 2025 AgriTech GenAI Platform by eco-innovaters. भारतीय किसान खातिर बनावल गेल।",
        footerDisclaimer: "AI-बनावल सलाह सिर्फ मार्गदर्शन खातिर अछि। जरूरी फैसला खातिर स्थानीय विशेषज्ञ सँ बात करू।"
    }
};

// Get current UI language from localStorage or default to English
function getUILanguage() {
    return localStorage.getItem('uiLanguage') || 'en';
}

// Set UI language
function setUILanguage(lang) {
    localStorage.setItem('uiLanguage', lang);
    applyTranslations();
}

// Get current AI response language from localStorage or default to English
function getAILanguage() {
    return localStorage.getItem('aiLanguage') || 'en';
}

// Set AI response language
function setAILanguage(lang) {
    localStorage.setItem('aiLanguage', lang);
}

// Apply translations to current page
function applyTranslations() {
    const lang = getUILanguage();
    const t = translations[lang] || translations.en;
    
    // Translate elements with data-translate attribute
    document.querySelectorAll('[data-translate]').forEach(element => {
        const key = element.getAttribute('data-translate');
        if (t[key]) {
            element.textContent = t[key];
        }
    });
    
    // Translate placeholders
    document.querySelectorAll('[data-translate-placeholder]').forEach(element => {
        const key = element.getAttribute('data-translate-placeholder');
        if (t[key]) {
            element.placeholder = t[key];
        }
    });
    
    // Translate title and subtitle
    const titleEl = document.querySelector('.page-title');
    const subtitleEl = document.querySelector('.page-subtitle');
    if (titleEl && titleEl.dataset.translateKey) {
        titleEl.textContent = t[titleEl.dataset.translateKey] || titleEl.textContent;
    }
    if (subtitleEl && subtitleEl.dataset.translateKey) {
        subtitleEl.textContent = t[subtitleEl.dataset.translateKey] || subtitleEl.textContent;
    }
}

// Initialize translations on page load
document.addEventListener('DOMContentLoaded', function() {
    applyTranslations();
    
    // Update language selector if it exists
    const langSelector = document.getElementById('uiLanguageSelector');
    if (langSelector) {
        langSelector.value = getUILanguage();
        langSelector.addEventListener('change', function() {
            setUILanguage(this.value);
        });
    }
    
    // Update AI language selector if it exists
    const aiLangSelector = document.getElementById('aiLanguageSelector');
    if (aiLangSelector) {
        aiLangSelector.value = getAILanguage();
        aiLangSelector.addEventListener('change', function() {
            setAILanguage(this.value);
        });
    }
});

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { translations, getUILanguage, setUILanguage, getAILanguage, setAILanguage, applyTranslations };
}


