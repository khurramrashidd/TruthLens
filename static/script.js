function analyzeText() {
  const text = document.getElementById("inputText").value;
  const loading = document.getElementById("loading");
  const dashboard = document.getElementById("dashboard");

  if (!text) {
    alert("Please enter some text to analyze.");
    return;
  }

  loading.classList.remove("hidden");
  dashboard.classList.add("hidden");

  fetch("/analyze", {
    method: "POST",
    body: new URLSearchParams({ text: text }),
    headers: { "Content-Type": "application/x-www-form-urlencoded" }
  })
  .then(res => res.json())
  .then(data => {
    loading.classList.add("hidden");
    dashboard.classList.remove("hidden");

    if (data.error) {
      document.getElementById("score").innerText = "Error: " + data.error;
      document.getElementById("flagged").innerText = "--";
      document.getElementById("explanation").innerText = "--";
    } else {
      document.getElementById("score").innerText = data.credibility_score + "/100";
      document.getElementById("flagged").innerText = 
        data.flagged_words.length > 0 ? data.flagged_words.join(", ") : "None";
      document.getElementById("explanation").innerText = data.explanation;
    }
  })
  .catch(err => {
    loading.classList.add("hidden");
    alert("Error analyzing text: " + err);
  });
}
