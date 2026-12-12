function formatNumber(value, decimals) {
  if (value === null || value === undefined) return "Not available";
  return Number(value).toLocaleString(undefined, {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals
  });
}

function renderBars(targetId, rows) {
  const target = document.getElementById(targetId);
  target.replaceChildren();
  if (!rows || rows.length === 0) {
    target.textContent = "No data available";
    return;
  }
  const max = Math.max(...rows.map((row) => row.count), 1);
  rows.forEach((row) => {
    const item = document.createElement("div");
    item.className = "bar-row";
    const label = document.createElement("span");
    label.textContent = row.label;
    const track = document.createElement("div");
    track.className = "bar-track";
    const fill = document.createElement("div");
    fill.className = "bar-fill";
    fill.style.width = `${(row.count / max) * 100}%`;
    track.append(fill);
    const count = document.createElement("span");
    count.className = "bar-count";
    count.textContent = row.count;
    item.append(label, track, count);
    target.append(item);
  });
}

function showDashboard(data) {
  const kpis = data.kpis;
  document.getElementById("bookings").textContent = formatNumber(kpis.bookings, 0);
  document.getElementById("cancellation-rate").textContent =
    kpis.cancellation_rate_percent === null ? "Not available" : `${formatNumber(kpis.cancellation_rate_percent, 1)}%`;
  document.getElementById("canceled-count").textContent = `${formatNumber(kpis.canceled_bookings, 0)} canceled bookings`;
  document.getElementById("average-adr").textContent =
    kpis.average_adr === null ? "Not available" : formatNumber(kpis.average_adr, 2);
  document.getElementById("lead-time").textContent =
    kpis.average_lead_time_days === null ? "Not available" : `${formatNumber(kpis.average_lead_time_days, 1)} days`;
  document.getElementById("stay-length").textContent = formatNumber(kpis.average_stay_nights, 1);
  renderBars("cancellation-chart", data.charts.cancellation_status);
  renderBars("hotel-chart", data.charts.hotel_type);
  renderBars("segment-chart", data.charts.market_segment);

  const missing = data.data_quality.missing_value_counts;
  document.getElementById("missing-total").textContent =
    `${data.data_quality.missing_value_cells} missing cells`;
  document.getElementById("quality-summary").textContent =
    data.data_quality.missing_value_cells === 0
      ? `No missing values detected across the ${data.sample_size} sampled rows.`
      : `Missing values detected in ${Object.keys(missing).length} columns across the ${data.sample_size} sampled rows.`;
  const list = document.getElementById("missing-list");
  list.replaceChildren();
  Object.entries(missing).forEach(([column, count]) => {
    const item = document.createElement("li");
    item.textContent = `${column}: ${count}`;
    list.append(item);
  });
  document.getElementById("loading").hidden = true;
  document.getElementById("dashboard").hidden = false;
}

async function loadDashboard() {
  try {
    const response = await fetch("/api/dashboard");
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || `Request failed (${response.status})`);
    showDashboard(data);
  } catch (error) {
    document.getElementById("loading").hidden = true;
    const notice = document.getElementById("error");
    notice.textContent = `Unable to load dashboard data: ${error.message}`;
    notice.hidden = false;
  }
}

loadDashboard();
