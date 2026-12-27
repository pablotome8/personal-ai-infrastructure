"use strict";
const group = document.querySelector("fieldset");
const report = document.querySelector("pre");
const fields = [...group.querySelectorAll("select")];
const names = ["Copia", "Servidor", "Actualizaciones"];
const priorities = ["fallo", "sin verificar", "correcto"];

function render() {
  report.textContent = fields
    .map((field, i) => ({ name: names[i], value: field.value }))
    .sort((a, b) => priorities.indexOf(a.value) - priorities.indexOf(b.value))
    .map(({ name, value }) => name + " · " + value)
    .join("\n");
}

group.addEventListener("change", render);
group.disabled = false;
render();
