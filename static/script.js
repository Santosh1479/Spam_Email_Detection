
async function askServer(text) {
    const r = await fetch('http://127.0.0.1:5000/api/check', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text })
    });
    return r.json();
}

document.getElementById('check').addEventListener('click', async () => {
    const ta = document.getElementById('inputText');
    const badge = document.getElementById('badge');
    const box = document.getElementById('resultBox');
    const label = document.getElementById('label');
    const prob = document.getElementById('prob');
    const txt = ta.value.trim();
    if (!txt) {
        badge.textContent = 'Enter text';
        box.classList.add('hidden');
        return;
    }
    badge.textContent = 'Analyzing...';
    try {
        const data = await askServer(txt);
        if (data.error) {
            badge.textContent = data.error;
            box.classList.add('hidden');
            return;
        }
        badge.textContent = 'Result';
        box.classList.remove('hidden');
        const p = Math.round(data.probability * 10000) / 100;
        if (data.label === 'spam') {
            label.textContent = 'Spam';
            label.style.color = '#ff6b6b';
            prob.textContent = `${p}% confidence`;
        } else {
            label.textContent = 'Not Spam';
            label.style.color = '#7ef5b3';
            prob.textContent = `${p}% confidence`;
        }
    } catch (e) {
        badge.textContent = 'Server error';
        box.classList.add('hidden');
    }
});
