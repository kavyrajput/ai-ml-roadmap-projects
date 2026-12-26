const sqft = document.getElementById("sqft");
const age = document.getElementById("age");
const beds = document.getElementById("beds");
const loc = document.getElementById("loc");
const sqftVal = document.getElementById("sqftVal");
const ageVal = document.getElementById("ageVal");
const priceOut = document.getElementById("priceOut");
const demandPct = document.getElementById("demandPct");
const demandBar = document.getElementById("demandBar");

function updateEstimate() {
  const s = Number(sqft.value);
  const a = Number(age.value);
  const b = Number(beds.value);
  const l = Math.min(10, Math.max(1, Number(loc.value) || 5));
  sqftVal.textContent = s;
  ageVal.textContent = a;

  const est = Math.max(18, 0.042 * s + 7.5 * b + 6.8 * l - 0.72 * a + 12);
  const demand = Math.min(99, Math.max(30, Math.round(l * 8.2 + (b * 2.5) - a * 0.55)));
  priceOut.textContent = `₹ ${est.toFixed(1)} Lakhs`;
  demandPct.textContent = `${demand}%`;
  demandBar.style.width = `${demand}%`;
}

[sqft, age, beds, loc].forEach(el => el.addEventListener("input", updateEstimate));
document.getElementById("uiForm").addEventListener("submit", (e) => {
  e.preventDefault();
  updateEstimate();
  priceOut.animate([{ transform: "scale(1)" }, { transform: "scale(1.06)" }, { transform: "scale(1)" }], { duration: 280 });
});

document.querySelectorAll(".tab-btn").forEach(btn => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
    document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById("tab-" + btn.dataset.tab).classList.add("active");
  });
});

document.getElementById("themeToggle").addEventListener("click", () => {
  document.body.classList.toggle("light");
});

updateEstimate();
