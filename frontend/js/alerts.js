/**
 * Alert Banner and Alerts Page Functionality
 */

// Load and display global alert banner
async function loadGlobalAlert() {
    try {
        const aiLang = localStorage.getItem('aiLanguage') || 'en';
        const response = await getFarmerAlerts(null, aiLang, false);
        
        if (response.success && response.alerts && response.alerts.length > 0) {
            const alert = response.alerts[0];
            displayGlobalAlert(alert);
        }
    } catch (error) {
        console.error('Failed to load global alert:', error);
    }
}

// Display global alert banner
function displayGlobalAlert(alert) {
    // Check if user has dismissed this alert
    const dismissedKey = `alert_dismissed_${alert.type}`;
    if (localStorage.getItem(dismissedKey)) {
        return;
    }
    
    const banner = document.getElementById('globalAlertBanner');
    if (!banner) return;
    
    const iconEl = banner.querySelector('.alert-banner-icon');
    const messageEl = banner.querySelector('.alert-banner-message');
    
    if (iconEl) iconEl.textContent = alert.icon;
    if (messageEl) {
        messageEl.textContent = alert.message;
        messageEl.style.cursor = 'pointer';
        messageEl.onclick = () => {
            window.location.href = 'alerts.html';
        };
    }
    
    banner.classList.remove('hidden');
    
    // Close button handler
    const closeBtn = banner.querySelector('.alert-banner-close');
    if (closeBtn) {
        closeBtn.onclick = () => {
            banner.classList.add('hidden');
            localStorage.setItem(dismissedKey, 'true');
        };
    }
}

// Initialize alert banner on page load
document.addEventListener('DOMContentLoaded', function() {
    // Only load if banner element exists
    if (document.getElementById('globalAlertBanner')) {
        loadGlobalAlert();
    }
});


