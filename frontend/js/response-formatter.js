/**
 * Shared function to format structured AI responses
 */
function formatStructuredResponse(text, element) {
    // Parse the structured format from AI response
    const sections = {
        actions: /✅\s*What you should do:([\s\S]*?)(?=📌|⚠️|🌱|$)/i,
        why: /📌\s*Why this matters:([\s\S]*?)(?=⚠️|🌱|$)/i,
        warning: /⚠️\s*Warning:([\s\S]*?)(?=🌱|$)/i,
        tip: /🌱\s*Tip:([\s\S]*?)$/i
    };
    
    let html = '<div class="structured-response">';
    
    // Extract actions
    const actionsMatch = text.match(sections.actions);
    if (actionsMatch) {
        const actionsText = actionsMatch[1].trim();
        const actionItems = actionsText.split(/[•\-\*]/).filter(item => item.trim());
        html += '<div class="structured-section"><h4>✅ What you should do:</h4><ul>';
        actionItems.forEach(item => {
            if (item.trim()) html += `<li>${item.trim()}</li>`;
        });
        html += '</ul></div>';
    }
    
    // Extract why
    const whyMatch = text.match(sections.why);
    if (whyMatch) {
        html += `<div class="structured-section"><h4>📌 Why this matters:</h4><p>${whyMatch[1].trim()}</p></div>`;
    }
    
    // Extract warning
    const warningMatch = text.match(sections.warning);
    if (warningMatch) {
        html += `<div class="structured-section"><h4>⚠️ Warning:</h4><p>${warningMatch[1].trim()}</p></div>`;
    }
    
    // Extract tip
    const tipMatch = text.match(sections.tip);
    if (tipMatch) {
        html += `<div class="structured-section"><h4>🌱 Tip:</h4><p>${tipMatch[1].trim()}</p></div>`;
    }
    
    // If no structured format found, display as plain text
    if (!actionsMatch && !whyMatch && !warningMatch && !tipMatch) {
        html = `<div class="result-content">${text.replace(/\n/g, '<br>')}</div>`;
    } else {
        html += '</div>';
    }
    
    element.innerHTML = html;
}


