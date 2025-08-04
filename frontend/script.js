async function sendText() {
  const text = document.getElementById("text-input").value;
  const response = await fetch('/text', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message: text })
  });
  const data = await response.json();
  document.getElementById("text-response").innerText = data.response;
}

async function sendImage() {
  const fileInput = document.getElementById("image-input");
  const file = fileInput.files[0];
  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch('/image', {
    method: 'POST',
    body: formData
  });
  const data = await response.json();
  document.getElementById("image-response").innerText = "Detected food items: " + data.food_items.join(", ");
}
