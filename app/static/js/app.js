// Wspólne funkcje frontendu (fetch do API, komunikaty).
async function api(path, options = {}) {
  const res = await fetch(path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || `Błąd ${res.status}`);
  }
  return res.status === 204 ? null : res.json();
}

function showAlert(message, type = "danger") {
  const box = document.getElementById("alerts");
  if (!box) return;
  box.innerHTML = `<div class="alert alert-${type} alert-dismissible" role="alert">
    ${message}<button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Zamknij"></button></div>`;
}

document.addEventListener("DOMContentLoaded", async () => {
  const badge = document.getElementById("api-status");
  if (!badge) return;
  try {
    await api("/api/health");
    badge.textContent = "działa";
    badge.className = "badge text-bg-success";
  } catch (e) {
    badge.textContent = "brak połączenia";
    badge.className = "badge text-bg-danger";
  }
});
