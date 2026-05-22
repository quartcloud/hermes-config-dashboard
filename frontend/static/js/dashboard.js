/**
 * Hermes Configuration Dashboard - JavaScript Module
 */

// Toast notification system
const toast = {
    container: document.getElementById('toast-container'),
    
    show(message, type = 'success') {
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.textContent = message;
        
        this.container.appendChild(toast);
        
        // Remove after 3 seconds
        setTimeout(() => {
            toast.remove();
        }, 3000);
    }
};

// Load configuration and populate form fields
async function loadConfiguration(endpoint, previewElementId) {
    try {
        const response = await fetch(`/api/${endpoint}`);
        const data = await response.json();
        
        if (data.success && data.data) {
            // Populate form fields with current values
            Object.keys(data.data).forEach(key => {
                const field = document.getElementById(`${key}-${endpoint === 'model' ? '' : endpoint}`);
                if (field) {
                    field.value = data.data[key] || '';
                }
            });
            
            // Update preview
            const previewElement = document.getElementById(previewElementId);
            if (previewElement) {
                previewElement.textContent = JSON.stringify(data.data, null, 2);
            }
        } else {
            toast.show(`Failed to load ${endpoint} settings: ${data.error}`, 'error');
        }
    } catch (error) {
        toast.show(`Network error loading ${endpoint} settings`, 'error');
        console.error('Error loading configuration:', error);
    }
}

// Handle form submission with validation
async function handleFormSubmit(formId, endpoint) {
    const form = document.getElementById(formId);
    
    // Basic client-side validation
    if (!form.checkValidity()) {
        form.reportValidity();
        return false;
    }
    
    try {
        const formData = new FormData(form);
        const data = Object.fromEntries(formData.entries());
        
        // Remove empty fields
        Object.keys(data).forEach(key => {
            if (!data[key] || data[key].trim() === '') {
                delete data[key];
            }
        });
        
        const response = await fetch(`/api/${endpoint}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        if (result.success) {
            toast.show(result.message || `${endpoint.charAt(0).toUpperCase() + endpoint.slice(1)} settings saved!`, 'success');
            
            // Reload configuration to show updated values
            loadConfiguration(endpoint, `preview-${endpoint === 'model' ? '' : endpoint}`);
        } else {
            toast.show(`Error: ${result.error}`, 'error');
        }
        
        return result.success;
    } catch (error) {
        toast.show('Network error saving settings', 'error');
        console.error('Error saving configuration:', error);
        return false;
    }
}

// Initialize dashboard on page load
document.addEventListener('DOMContentLoaded', () => {
    // Determine which page we're on
    const currentPath = window.location.pathname;
    
    if (currentPath.includes('/model')) {
        loadConfiguration('model', 'model-preview');
    } else if (currentPath.includes('/gateway')) {
        loadConfiguration('gateway', 'gateway-preview');
    }
});

// HTMX override for custom error handling
htmx.config.handleErrors = function(event, xhr, elt) {
    const response = JSON.parse(xhr.responseText);
    
    if (!response.success && response.error) {
        toast.show(`Error: ${response.error}`, 'error');
        
        // Highlight form fields with errors
        Object.keys(response.errors || {}).forEach(field => {
            const input = document.getElementById(field);
            if (input) {
                input.classList.add('error');
                input.classList.remove('success');
            }
        });
    }
};

// Add success indicator to form after submission
document.addEventListener('htmx:afterRequest', function(event) {
    const target = event.target;
    
    // Remove error classes if request was successful
    document.querySelectorAll('.error').forEach(el => {
        el.classList.remove('error');
        el.classList.add('success');
    });
});
