// Small animations script for extra HUD effects
document.addEventListener('DOMContentLoaded', () => {
    // We could listen for alert triggers via a backend polling mechanism
    // Here we'll just demonstrate the JS interface:
    window.triggerAlert = function(isAlert) {
        const overlay = document.getElementById('alert-overlay');
        const statusInd = document.querySelector('.status-indicator');
        if(isAlert) {
            overlay.classList.remove('hidden');
            statusInd.style.backgroundColor = 'var(--neon-red)';
            statusInd.style.boxShadow = '0 0 10px var(--neon-red)';
        } else {
            overlay.classList.add('hidden');
            statusInd.style.backgroundColor = 'var(--neon-green)';
            statusInd.style.boxShadow = '0 0 10px var(--neon-green)';
        }
    }
});
