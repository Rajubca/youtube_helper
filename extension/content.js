// content.js
console.log("VidIQ Clone Content Script Loaded");

// Create overlay
const overlay = document.createElement('div');
overlay.id = 'vidiq-clone-overlay';
overlay.innerHTML = `
  <div class="vidiq-header">
    <h3>VidIQ Clone</h3>
    <button id="vidiq-close">X</button>
  </div>
  <div id="vidiq-content">
    <p>Loading stats...</p>
  </div>
`;

document.body.appendChild(overlay);

document.getElementById('vidiq-close').addEventListener('click', () => {
    overlay.style.display = 'none';
});

// Fetch data
// We must use credentials: 'include' to send the session cookie
fetch('http://localhost:8000/api/youtube/stats/', { credentials: 'include' })
  .then(response => {
    if (response.status === 403 || response.status === 401) {
        throw new Error('Please log in via the Dashboard');
    }
    return response.json();
  })
  .then(data => {
      const content = document.getElementById('vidiq-content');
      if (data.error) {
           content.innerHTML = `<p class="error">${data.error}</p>`;
      } else {
           content.innerHTML = `
             <div class="stat-row">
                <span>Subscribers:</span>
                <strong>${data.subscriberCount ? parseInt(data.subscriberCount).toLocaleString() : '0'}</strong>
             </div>
             <div class="stat-row">
                <span>Views:</span>
                <strong>${data.viewCount ? parseInt(data.viewCount).toLocaleString() : '0'}</strong>
             </div>
             <div class="stat-row">
                <span>Videos:</span>
                <strong>${data.videoCount ? parseInt(data.videoCount).toLocaleString() : '0'}</strong>
             </div>
           `;
      }
  })
  .catch(err => {
      const content = document.getElementById('vidiq-content');
      content.innerHTML = `
        <p class="error">${err.message}</p>
        <div style="margin-top: 10px;">
            <a href="http://localhost:3000" target="_blank" style="color: cyan; text-decoration: underline;">Open Dashboard to Login</a>
        </div>
      `;
  });
