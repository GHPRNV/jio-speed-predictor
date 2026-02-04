// JIO Speed Predictor - PWA JavaScript

// DOM Elements
const signalSlider = document.getElementById('signal');
const signalValue = document.getElementById('signal-value');
const signalQuality = document.getElementById('signal-quality');
const radioOptions = document.querySelectorAll('.radio-option');
const predictBtn = document.getElementById('predict-btn');
const resultCard = document.getElementById('result');
const speedValue = document.getElementById('speed-value');
const qualityMessage = document.getElementById('quality-message');
const rawSpeed = document.getElementById('raw-speed');

// Update signal display
signalSlider.addEventListener('input', (e) => {
    const value = parseInt(e.target.value);
    signalValue.textContent = `${value} dBm`;
    
    // Update quality indicator
    if (value >= -70) {
        signalQuality.textContent = 'Excellent';
        signalQuality.style.color = '#48bb78';
    } else if (value >= -85) {
        signalQuality.textContent = 'Good';
        signalQuality.style.color = '#667eea';
    } else if (value >= -100) {
        signalQuality.textContent = 'Moderate';
        signalQuality.style.color = '#ed8936';
    } else {
        signalQuality.textContent = 'Weak';
        signalQuality.style.color = '#f56565';
    }
});

// Radio button selection
radioOptions.forEach(option => {
    option.addEventListener('click', () => {
        radioOptions.forEach(o => o.classList.remove('selected'));
        option.classList.add('selected');
        option.querySelector('input').checked = true;
    });
});

// Predict button click
predictBtn.addEventListener('click', async () => {
    const signal = parseInt(signalSlider.value);
    const isDownload = parseInt(document.querySelector('input[name="type"]:checked').value);
    
    predictBtn.disabled = true;
    predictBtn.classList.add('loading');
    
    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                signal_strength: signal,
                is_download: isDownload
            })
        });
        
        if (!response.ok) {
            throw new Error('Prediction failed');
        }
        
        const data = await response.json();
        
        // Display result
        speedValue.textContent = data.speed_mbps.toFixed(2);
        qualityMessage.textContent = data.message;
        qualityMessage.className = `quality-message ${data.quality}`;
        rawSpeed.textContent = `Raw Prediction: ${data.speed_kbps} Kbps`;
        
        resultCard.classList.remove('hidden');
        resultCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        
    } catch (error) {
        console.error('Error:', error);
        alert('Failed to get prediction. Please try again.');
    } finally {
        predictBtn.disabled = false;
        predictBtn.classList.remove('loading');
    }
});

// Register Service Worker for PWA
if ('serviceWorker' in navigator) {
    window.addEventListener('load', async () => {
        try {
            const registration = await navigator.serviceWorker.register('/sw.js');
            console.log('ServiceWorker registered:', registration.scope);
        } catch (error) {
            console.log('ServiceWorker registration failed:', error);
        }
    });
}

// PWA Install Prompt
let deferredPrompt;
const installPrompt = document.getElementById('install-prompt');
const installBtn = document.getElementById('install-btn');
const dismissBtn = document.getElementById('dismiss-btn');

window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    deferredPrompt = e;
    installPrompt.classList.remove('hidden');
});

installBtn.addEventListener('click', async () => {
    if (deferredPrompt) {
        deferredPrompt.prompt();
        const { outcome } = await deferredPrompt.userChoice;
        console.log('Install prompt outcome:', outcome);
        deferredPrompt = null;
    }
    installPrompt.classList.add('hidden');
});

dismissBtn.addEventListener('click', () => {
    installPrompt.classList.add('hidden');
});

window.addEventListener('appinstalled', () => {
    console.log('PWA installed successfully');
    installPrompt.classList.add('hidden');
});
