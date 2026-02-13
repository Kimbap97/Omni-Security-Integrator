// static/js/monitor.js
async function fetchAlerts() {
    const response = await fetch('/api/vulnerabilities/');
    const data = await response.json();
    console.log("[*] Actualizando panel de seguridad...", data);
    // Lógica para actualizar el DOM con los nuevos reportes
}
setInterval(fetchAlerts, 5000); // Actualiza cada 5 segundos