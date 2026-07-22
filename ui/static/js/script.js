async function updateDetection() {
  try {
    const response = await fetch("/detection");
    const data = await response.json();

    document.getElementById("plate").textContent = data.plate;
    document.getElementById("yolo").textContent = data.yolo_conf;
    document.getElementById("ocr").textContent = data.ocr_conf;
    document.getElementById("status").textContent = data.status;
  } catch (error) {
    console.log(error);
  }
}

async function updateHistory() {
  try {
    const response = await fetch("/history");
    const data = await response.json();

    const table = document.getElementById("historyTable");
    table.innerHTML = "";

    if (data.length === 0) {
      table.innerHTML = `
        <tr>
          <td colspan="6">
            No Detection Data
          </td>
        </tr>
      `;
      return;
    }

    data.forEach((row, index) => {
      table.innerHTML += `
        <tr>
          <td>${index + 1}</td>
          <td>${row.plate}</td>
          <td>${Number(row.confidence).toFixed(2)}</td>
          <td>${row.date}</td>
          <td>${row.time}</td>
          <td>VALID</td>
        </tr>
      `;
    });
  } catch (error) {
    console.log(error);
  }
}

updateDetection();
updateHistory();

setInterval(updateDetection, 300);
setInterval(updateHistory, 1000);