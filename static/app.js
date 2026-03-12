// static/app.js
const predictBtn = document.getElementById("predictBtn");
const clearBtn = document.getElementById("clearBtn");
const inputText = document.getElementById("inputText");
const resultsDiv = document.getElementById("results");
const predList = document.getElementById("predList");

predictBtn.addEventListener("click", async () => {
  const text = inputText.value.trim();
  if (!text) return alert("Please enter some text.");

  predictBtn.disabled = true;
  predictBtn.innerText = "Predicting...";

  try {
    const res = await fetch("/predict", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({text})
    });
    const data = await res.json();
    if (res.status !== 200) {
      alert(data.error || "Prediction error");
      return;
    }

    // render
    predList.innerHTML = "";
    data.predictions.forEach(p => {
      const li = document.createElement("li");
      li.innerHTML = `<span style="font-weight:600">${p.label}</span><span>${(p.score*100).toFixed(1)}%</span>`;
      predList.appendChild(li);
    });
    resultsDiv.classList.remove("hidden");
  } catch (err) {
    alert("Server error. Is the backend running?");
    console.error(err);
  } finally {
    predictBtn.disabled = false;
    predictBtn.innerText = "Predict Emotion";
  }
});

clearBtn.addEventListener("click", () => {
  inputText.value = "";
  resultsDiv.classList.add("hidden");
  predList.innerHTML = "";
});
