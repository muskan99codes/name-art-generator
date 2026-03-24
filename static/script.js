async function createDesign() {
  const name = document.getElementById("name").value;
  const style = document.getElementById("style").value;

  const res = await fetch("/design", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, style })
  });

  const data = await res.json();
  document.getElementById("output").textContent = data.art;

  loadDesigns();
}

// READ
async function loadDesigns() {
  const res = await fetch("/designs");
  const data = await res.json();

  let html = "";

  data.forEach(d => {
    html += `
    <div  class="card">
      <pre id="art-${d.id}">${d.art}</pre>
      <button onclick="copyDesign(${d.id})">Copy</button>
      <button onclick="deleteDesign(${d.id})">Delete</button>
    </div>
    `;
  });

  document.getElementById("designs").innerHTML = html;
}

// DELETE
async function deleteDesign(id) {
  await fetch("/design/" + id, { method: "DELETE" });
  loadDesigns();
}

// COPY
function copyDesign(id) {
  const text = document.getElementById("art-" + id).textContent;
  navigator.clipboard.writeText(text);
  alert("Copied!");
}

// Load on start
loadDesigns();