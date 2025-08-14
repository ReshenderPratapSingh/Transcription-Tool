document.getElementById("transcribe-btn").addEventListener("click", async function () {
    const url = document.getElementById("youtube-url").value;
    if (!url) {
        alert("Please enter a YouTube URL.");
        return;
    }

    document.getElementById("status").innerText = "📥 Downloading audio...";
    const response = await fetch('/transcribe', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ url: url })
    });

    const data = await response.json();

    document.getElementById("status").innerText = "🧠 Transcribing...";
    document.getElementById("transcript-preview").value = data.transcript;
    document.getElementById("status").innerText = "✅ Done! Transcript displayed.";
});
