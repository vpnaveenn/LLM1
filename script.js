document.getElementById('ad-form').addEventListener('submit', function(event) {
    event.preventDefault();

    // Get form values
    const productName = document.getElementById('product-name').value;
    const targetAudience = document.getElementById('target-audience').value;
    const keyFeature = document.getElementById('key-feature').value;
    const callToAction = document.getElementById('call-to-action').value;
    const toneOfVoice = document.getElementById('tone-of-voice').value;

    // --- Prompt Generation Logic ---

    // Title ideas (up to 100 chars, first 40 are key)
    const title1 = `${productName}: ${keyFeature}.`;
    const title2 = `Your new favorite ${productName} is here.`;
    const title3 = `${keyFeature}? Try ${productName} today!`;

    // Description ideas (up to 500 chars)
    let baseDescription = `Discover ${productName}, the perfect solution for ${targetAudience}. Experience ${keyFeature} and see the difference. ${callToAction} to get started!`;

    // Adjust description based on tone
    switch (toneOfVoice) {
        case 'Friendly':
            baseDescription = `Hey, ${targetAudience}! You'll love how ${productName} helps you with ${keyFeature}. Ready to give it a try? ${callToAction}!`;
            break;
        case 'Professional':
            baseDescription = `For the discerning ${targetAudience}: ${productName} offers ${keyFeature}. An elevated experience awaits. ${callToAction}.`;
            break;
        case 'Playful':
            baseDescription = `Psst, ${targetAudience}! Tired of the same old thing? ${productName} brings you ${keyFeature} like never before. Let's go! ${callToAction}!`;
            break;
        case 'Inspirational':
            baseDescription = `Imagine achieving your goals. With ${productName}, ${keyFeature} is within reach. Start your journey today. ${callToAction}.`;
            break;
        case 'Urgent':
            baseDescription = `Don't wait, ${targetAudience}! Get ${keyFeature} with ${productName} now before it's too late. Limited time offer. ${callToAction}!`;
            break;
    }

    // --- Display Output ---
    const adTitleElement = document.getElementById('ad-title');
    const adDescriptionElement = document.getElementById('ad-description');

    // For simplicity, we'll just use one of the generated titles and the tailored description.
    // A more advanced version could show multiple options.
    adTitleElement.innerHTML = `<strong>Title Suggestion:</strong><p>${title1}</p>`;
    adDescriptionElement.innerHTML = `<strong>Description Suggestion:</strong><p>${baseDescription}</p>`;

    // Make the output visible
    document.getElementById('ad-output').style.display = 'block';
});

// Initially hide the output div
document.getElementById('ad-output').style.display = 'none';