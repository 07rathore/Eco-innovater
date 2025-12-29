/**
 * API Communication Module
 * Handles all backend API calls
 */

const API_BASE_URL = 'http://127.0.0.1:5000';

/**
 * Make API request with error handling
 */
async function apiRequest(endpoint, method = 'GET', data = null) {
    try {
        const options = {
            method: method,
            headers: {
                'Content-Type': 'application/json'
            }
        };

        if (data) {
            options.body = JSON.stringify(data);
        }

        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

/**
 * Get crop advice
 */
async function getCropAdvice(cropName, location, monthSeason, language = 'en') {
    return await apiRequest('/api/crop-advice', 'POST', {
        crop_name: cropName,
        location: location,
        month_season: monthSeason,
        language: language
    });
}

/**
 * Get weather alert
 */
async function getWeatherAlert(location, language = 'en') {
    return await apiRequest('/api/weather-alert', 'POST', {
        location: location,
        language: language
    });
}

/**
 * Get fertilizer guidance
 */
async function getFertilizerGuidance(crop, growthStage, language = 'en') {
    return await apiRequest('/api/fertilizer', 'POST', {
        crop: crop,
        growth_stage: growthStage,
        language: language
    });
}

/**
 * Get market insights
 */
async function getMarketInsights(crop, marketDistrict, language = 'en') {
    return await apiRequest('/api/market', 'POST', {
        crop: crop,
        market_district: marketDistrict,
        language: language
    });
}

/**
 * Get farmer alerts
 */
async function getFarmerAlerts(location = null, language = 'en', getAll = false) {
    return await apiRequest('/api/alerts', 'POST', {
        location: location,
        language: language,
        get_all: getAll
    });
}

/**
 * Health check
 */
async function healthCheck() {
    return await apiRequest('/api/health', 'GET');
}


