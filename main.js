const exercises = JSON.parse('{{ exercises | tojson | safe }}');

function loadExercise() {
    let selectedId = document.getElementById("exerciseSelect").value;
    let ex = exercises.find(e => e.id == selectedId);
    document.getElementById("exerciseDesc").innerText = ex.desc;
}

async function runCode() {
    const code = document.getElementById("code").value;
    const res = await fetch("/run", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ code })
    });
    const data = await res.json();
    document.getElementById("result").innerHTML =
        data.error
            ? `<p class="error">❌ Error: ${data.error}</p><p class="hint">💡 Hint: ${data.hint}</p>`
            : `<p class="success">✅ Output:<br>${data.output}</p>`;
}
