import './style.css';

const fileInput = document.getElementById('file-input');
const dropZone = document.getElementById('drop-zone');

// Camera elements
const cameraSection = document.getElementById('camera-section');
const cameraPreview = document.getElementById('camera-preview');
const captureCanvas = document.getElementById('capture-canvas');
const keyboardHint = document.getElementById('keyboard-hint');
const cameraFlash = document.getElementById('camera-flash');
const cameraStatus = document.getElementById('camera-status');
const tabUpload = document.getElementById('tab-upload');
const tabCamera = document.getElementById('tab-camera');

// Camera state
let cameraStream = null;
let isCameraActive = false;
let currentMode = 'upload'; // 'upload' or 'camera'

// Mode Toggle
tabUpload.addEventListener('click', () => switchMode('upload'));
tabCamera.addEventListener('click', () => switchMode('camera'));

function switchMode(mode) {
    currentMode = mode;

    // Update tabs
    tabUpload.classList.toggle('active', mode === 'upload');
    tabCamera.classList.toggle('active', mode === 'camera');

    // Show/hide sections
    dropZone.style.display = mode === 'upload' ? 'block' : 'none';
    cameraSection.style.display = mode === 'camera' ? 'block' : 'none';

    // Auto-start/stop camera based on mode
    if (mode === 'camera') {
        startCamera();
    } else if (isCameraActive) {
        stopCamera();
    }
}

async function startCamera() {
    try {
        cameraStatus.textContent = 'Requesting camera access...';
        cameraStatus.style.display = 'block';
        keyboardHint.style.display = 'none';

        cameraStream = await navigator.mediaDevices.getUserMedia({
            video: {
                width: { ideal: 1280 },
                height: { ideal: 960 },
                facingMode: 'environment' // Prefer back camera on mobile
            },
            audio: false
        });

        cameraPreview.srcObject = cameraStream;
        isCameraActive = true;

        cameraStatus.style.display = 'none';
        keyboardHint.style.display = 'flex';

    } catch (error) {
        console.error('Camera access error:', error);
        cameraStatus.textContent = '❌ Camera access denied. Please allow camera permissions.';
        cameraStatus.style.color = '#ef4444';
    }
}

function stopCamera() {
    if (cameraStream) {
        cameraStream.getTracks().forEach(track => track.stop());
        cameraStream = null;
    }

    cameraPreview.srcObject = null;
    isCameraActive = false;
    keyboardHint.style.display = 'none';
    if (cameraStatus) {
        cameraStatus.style.display = 'none';
    }
}

// Spacebar capture
document.addEventListener('keydown', (e) => {
    if (e.code === 'Space' && currentMode === 'camera' && isCameraActive) {
        e.preventDefault(); // Prevent page scroll
        capturePhoto();
    }
});

async function capturePhoto() {
    if (!cameraStream) return;

    // Flash effect
    cameraFlash.classList.add('flash');
    setTimeout(() => cameraFlash.classList.remove('flash'), 300);

    // Capture frame to canvas
    const video = cameraPreview;
    captureCanvas.width = video.videoWidth;
    captureCanvas.height = video.videoHeight;

    const ctx = captureCanvas.getContext('2d');
    // Flip horizontally to match preview mirror
    ctx.translate(captureCanvas.width, 0);
    ctx.scale(-1, 1);
    ctx.drawImage(video, 0, 0);

    // Convert to blob and process
    captureCanvas.toBlob(async (blob) => {
        if (blob) {
            const file = new File([blob], 'shadow-capture.jpg', { type: 'image/jpeg' });
            handleFile(file);
        }
    }, 'image/jpeg', 0.9);
}

// Drag and Drop
dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.style.borderColor = 'var(--accent-primary)';
});

dropZone.addEventListener('dragleave', (e) => {
    e.preventDefault();
    dropZone.style.borderColor = 'var(--glass-border)';
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.style.borderColor = 'var(--glass-border)';
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFile(files[0]);
    }
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        handleFile(e.target.files[0]);
    }
});

async function handleFile(file) {
    if (!file.type.startsWith('image/')) {
        alert('Please upload an image file.');
        return;
    }

    // Convert file to base64 and store in sessionStorage
    const reader = new FileReader();
    reader.onload = (e) => {
        // Store image data for results page
        sessionStorage.setItem('shadowImage', e.target.result);
        sessionStorage.setItem('shadowImageType', file.type);

        // Redirect to results page
        window.location.href = '/results.html';
    };
    reader.readAsDataURL(file);
}

