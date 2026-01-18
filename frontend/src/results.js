import './style.css';
import './results.css';

// Get image data from sessionStorage
const imageData = sessionStorage.getItem('shadowImage');
const imageMimeType = sessionStorage.getItem('shadowImageType') || 'image/jpeg';

const loadingIndicator = document.getElementById('loading-indicator');
const loadingText = document.getElementById('loading-text');
const reasoningPipeline = document.getElementById('reasoning-pipeline');
const resultsSection = document.getElementById('results-section');
const originalImage = document.getElementById('original-image');
const storyText = document.getElementById('story-text');

// Stage name mapping for display
const stageNames = {
    'shadow_parsing': 'shadow-parsing',
    'concept_proposal': 'concept-proposal',
    'image_prompt': 'image-prompt',
    'story_outline': 'story-outline',
    'story': 'final',
    'image': null  // No stage display for image
};

// Stage toggle function (global for onclick)
window.toggleStage = function (stageName) {
    const content = document.getElementById(`content-${stageName}`);
    const stage = document.getElementById(`stage-${stageName}`);
    content.classList.toggle('expanded');
    stage.classList.toggle('collapsed');
};

// Check if we have image data
if (!imageData) {
    loadingIndicator.style.display = 'none';
    alert('No image data found. Please capture or upload a shadow first.');
    window.location.href = '/';
} else {
    // Show original image
    originalImage.src = imageData;

    // Process the image with streaming
    processImageStream();
}

async function processImageStream() {
    try {
        loadingText.textContent = 'Preparing image...';

        // Convert base64 to blob
        const response = await fetch(imageData);
        const blob = await response.blob();
        const file = new File([blob], 'shadow.jpg', { type: imageMimeType });

        const formData = new FormData();
        formData.append('file', file);

        loadingText.textContent = 'Connecting to AI...';

        // Show reasoning pipeline immediately
        reasoningPipeline.style.display = 'block';

        // Use streaming endpoint with fetch (not EventSource, since we need POST)
        const streamResponse = await fetch('http://localhost:8000/process-shadow-stream', {
            method: 'POST',
            body: formData
        });

        if (!streamResponse.ok) {
            throw new Error(`API Error: ${streamResponse.statusText}`);
        }

        const reader = streamResponse.body.getReader();
        const decoder = new TextDecoder();
        let buffer = '';
        let receivedStory = null;
        let receivedImage = null;
        let reasoningData = {};

        // Hide loading indicator once streaming starts
        loadingIndicator.style.display = 'none';

        while (true) {
            const { done, value } = await reader.read();
            if (done) break;

            buffer += decoder.decode(value, { stream: true });

            // Process complete SSE messages
            const lines = buffer.split('\n\n');
            buffer = lines.pop(); // Keep incomplete message in buffer

            for (const message of lines) {
                if (!message.trim()) continue;

                // Parse SSE format
                const eventMatch = message.match(/event: (\w+)/);
                const dataMatch = message.match(/data: (.+)/s);

                if (dataMatch) {
                    try {
                        const eventData = JSON.parse(dataMatch[1]);
                        const eventType = eventMatch ? eventMatch[1] : 'stage';

                        if (eventType === 'stage') {
                            handleStageEvent(eventData, reasoningData);

                            // Store story and image data
                            if (eventData.stage === 'story' && eventData.status === 'complete') {
                                receivedStory = eventData.data;
                            }
                            if (eventData.stage === 'image' && eventData.status === 'complete') {
                                receivedImage = eventData.data;
                            }
                        } else if (eventType === 'complete') {
                            // All done - show final results
                            displayFinalResults(receivedStory, receivedImage, reasoningData);
                        }
                    } catch (e) {
                        console.error('Error parsing SSE data:', e);
                    }
                }
            }
        }

    } catch (error) {
        console.error('Error:', error);
        loadingIndicator.style.display = 'none';
        reasoningPipeline.style.display = 'none';
        alert('Something went wrong! Is the backend server running?');
    }
}

function handleStageEvent(eventData, reasoningData) {
    const { stage, status, data } = eventData;
    const displayStageName = stageNames[stage];

    if (status === 'processing') {
        // Show processing indicator
        if (displayStageName) {
            updateStageStatus(displayStageName, '⏳');
            loadingText.textContent = `Processing: ${stage.replace('_', ' ')}...`;
        }
    } else if (status === 'complete') {
        // Show completed with data
        if (displayStageName) {
            updateStageStatus(displayStageName, '✅');

            // Render user-friendly content instead of JSON
            const contentElement = document.getElementById(`content-${displayStageName}`);
            if (contentElement && data) {
                contentElement.innerHTML = renderStageContent(stage, data);
                contentElement.classList.add('expanded');
            }

            // Store reasoning data
            reasoningData[stage] = data;
        }

        // Update loading text
        if (stage === 'story') {
            loadingText.textContent = 'Generating illustration...';
        } else if (stage === 'image') {
            loadingText.textContent = 'Complete!';
        }
    }
}

/**
 * Render compact one-line content for each reasoning stage
 */
function renderStageContent(stage, data) {
    switch (stage) {
        case 'shadow_parsing':
            return renderShadowParsing(data);
        case 'concept_proposal':
            return renderConceptProposal(data);
        case 'image_prompt':
            return renderImagePrompt(data);
        case 'story_outline':
            return renderStoryOutline(data);
        default:
            return `<span class="compact-text">${JSON.stringify(data)}</span>`;
    }
}

function renderShadowParsing(data) {
    const features = data.contour_features || [];
    const shape = data.geometric_shape || 'abstract form';
    const emotion = data.emotional_association || 'mysterious';

    // Compact one-line format
    const featureTags = features.slice(0, 3).map(f => `<span class="inline-tag">${f}</span>`).join('');

    return `
        <div class="compact-stage">
            <span class="compact-text">${shape}</span>
            <span class="compact-divider">•</span>
            ${featureTags}
            <span class="compact-divider">•</span>
            <span class="mood-inline">${emotion}</span>
        </div>
    `;
}

function renderConceptProposal(data) {
    const candidates = data.candidates || [];
    const selectedIdx = data.selected || 0;
    const selected = candidates[selectedIdx];

    if (!selected) {
        return `<div class="compact-stage"><span class="compact-text">Mystery Creature</span></div>`;
    }

    // Show only selected concept in one line
    return `
        <div class="compact-stage">
            <span class="concept-inline">${selected.name}</span>
            <span class="compact-reason">— ${selected.reason}</span>
        </div>
    `;
}

function renderImagePrompt(data) {
    const prompt = data.prompt || 'A cute cartoon creature';
    const style = data.style || 'Studio Ghibli';

    // Truncate long prompts
    const shortPrompt = prompt.length > 80 ? prompt.substring(0, 80) + '...' : prompt;

    return `
        <div class="compact-stage">
            <span class="compact-text">${shortPrompt}</span>
            <span class="style-inline">${style}</span>
        </div>
    `;
}

function renderStoryOutline(data) {
    const moral = data.moral || 'Every shape has a story';

    // Extract keywords from story structure
    const keywords = [];
    if (data.beginning) keywords.push(extractKeyword(data.beginning));
    if (data.development) keywords.push(extractKeyword(data.development));
    if (data.climax) keywords.push(extractKeyword(data.climax));
    if (data.resolution) keywords.push(extractKeyword(data.resolution));

    const keywordTags = keywords.filter(k => k).slice(0, 4).map(k => `<span class="keyword-tag">${k}</span>`).join('');

    return `
        <div class="compact-stage">
            ${keywordTags}
            <span class="moral-inline">💎 ${moral}</span>
        </div>
    `;
}

// Helper to extract a keyword from a sentence
function extractKeyword(text) {
    if (!text) return '';
    // Get first 2-3 meaningful words
    const words = text.split(' ').filter(w => w.length > 3).slice(0, 2);
    return words.join(' ');
}

function displayFinalResults(story, image, reasoningData) {
    // Update final stage with summary
    const finalContent = document.getElementById('content-final');
    if (finalContent && reasoningData.concept_proposal) {
        const selected = reasoningData.concept_proposal.selected || 0;
        const candidates = reasoningData.concept_proposal.candidates || [];
        const selectedName = candidates[selected]?.name || 'Unknown';
        const moral = reasoningData.story_outline?.moral || 'Every shadow has a story';

        finalContent.innerHTML = `
            <div class="final-summary">
                <p><strong>Selected Concept:</strong> ${selectedName}</p>
                <p><strong>Moral:</strong> ${moral}</p>
            </div>
        `;
        finalContent.classList.add('expanded');
        updateStageStatus('final', '✅');
    }

    // Show results section
    resultsSection.classList.add('visible');

    // Display story
    if (story) {
        storyText.innerHTML = story.replace(/\n/g, '<br>');
    }

    // Display AI generated image
    const aiImageContainer = document.getElementById('ai-image-container');
    if (image) {
        aiImageContainer.innerHTML = `<img src="data:image/png;base64,${image}" class="image-display" alt="AI Generated Art">`;
    } else {
        aiImageContainer.innerHTML = '<span style="color: var(--accent-secondary);">Image generation unavailable</span>';
    }
}

function updateStageStatus(stageName, status) {
    const statusEl = document.getElementById(`status-${stageName}`);
    if (statusEl) {
        statusEl.textContent = status;
        if (status === '✅') {
            statusEl.parentElement.parentElement.classList.add('completed');
        }
    }
}
