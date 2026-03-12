document.addEventListener('DOMContentLoaded', () => {
    const btnWebcam = document.getElementById('btn-webcam');
    const btnVideo = document.getElementById('btn-video');
    const btnImage = document.getElementById('btn-image');
    const uploadPanel = document.getElementById('upload-panel');
    const videoFeed = document.getElementById('video-feed');
    const safetyLog = document.getElementById('safety-log');

    function log(message, type="system") {
        const entry = document.createElement('div');
        entry.className = `log-entry ${type}`;
        const time = new Date().toLocaleTimeString();
        entry.innerText = `[${time}] ${message}`;
        safetyLog.prepend(entry);
    }

    btnWebcam.addEventListener('click', () => {
        btnWebcam.classList.add('active');
        btnVideo.classList.remove('active');
        btnImage.classList.remove('active');
        uploadPanel.classList.add('hidden');
        videoFeed.src = "/video_feed";
        log("Switched to Live Webcam streaming from localhost");
    });

    btnVideo.addEventListener('click', () => {
        btnVideo.classList.add('active');
        btnWebcam.classList.remove('active');
        btnImage.classList.remove('active');
        uploadPanel.classList.remove('hidden');
        videoFeed.src = "";
        log("Switched to Video Upload mode. Waiting for file...");
    });

    btnImage.addEventListener('click', () => {
        btnImage.classList.add('active');
        btnWebcam.classList.remove('active');
        btnVideo.classList.remove('active');
        uploadPanel.classList.remove('hidden');
        videoFeed.src = "";
        log("Switched to Image Upload mode. Waiting for file...");
    });

    // To properly simulate the telemetry for this demo (as video_feed runs dynamically on backend)
    // we would actually need a websocket or similar to get live numbers, but for the HUD feel:
    setInterval(() => {
        // Randomly jitter telemetry to look alive if webcam is running
        if(btnWebcam.classList.contains('active')) {
            const fps = (Math.random() * 5 + 25).toFixed(1);
            document.getElementById('fps-counter').innerText = fps;
            document.getElementById('conf-score').innerText = (Math.random() * 10 + 80).toFixed(0) + '%';
        }
    }, 1000);
});
