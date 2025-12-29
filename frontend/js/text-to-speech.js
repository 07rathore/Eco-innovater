
const synth = window.speechSynthesis;
let currentUtterance = null;
let isPaused = false;

function speak(text, lang = 'en-US', onEndCallback = null) {
    if (synth.speaking) {
        console.error('SpeechSynthesis.speaking');
        return;
    }

    if (text !== '') {
        currentUtterance = new SpeechSynthesisUtterance(text);
        currentUtterance.lang = lang;

        currentUtterance.onend = function(event) {
            console.log('SpeechSynthesisUtterance.onend');
            isPaused = false;
            if(onEndCallback) onEndCallback();
        }

        currentUtterance.onerror = function(event) {
            console.error('SpeechSynthesisUtterance.onerror');
            isPaused = false;
        }
        
        synth.speak(currentUtterance);
    }
}

function stopSpeaking() {
    if (synth.speaking) {
        synth.cancel();
        isPaused = false;
        if (currentUtterance && currentUtterance.onend) {
            currentUtterance.onend();
        }
    }
}

function togglePause() {
    if (synth.speaking && !isPaused) {
        synth.pause();
        isPaused = true;
    } else if (isPaused) {
        synth.resume();
        isPaused = false;
    }
}

function isSpeaking() {
    return synth.speaking;
}

function isPausedState() {
    return isPaused;
}
