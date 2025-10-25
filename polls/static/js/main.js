
// document.addEventListener('DOMContentLoaded', function() {
//     // Sidebar Toggle Functionality
//     const filterToggle = document.getElementById('filter-toggle');
//     const sidebar = document.getElementById('filter-sidebar');
//     const sidebarClose = document.getElementById('sidebar-close');
//     const overlay = document.getElementById('sidebar-overlay');

//     function openSidebar() {
//         sidebar.classList.add('open');
//         overlay.classList.add('open');
//         document.body.classList.add('sidebar-open');
//     }

//     function closeSidebar() {
//         sidebar.classList.remove('open');
//         overlay.classList.remove('open');
//         document.body.classList.remove('sidebar-open');
//     }

//     if (filterToggle) {
//         filterToggle.addEventListener('click', openSidebar);
//     }

//     if (sidebarClose) {
//         sidebarClose.addEventListener('click', closeSidebar);
//     }

//     if (overlay) {
//         overlay.addEventListener('click', closeSidebar);
//     }

//     // Dropdown Toggle for Filters
//     document.querySelectorAll('.filter-header').forEach(header => {
//         header.addEventListener('click', function() {
//             const section = this.parentElement;
//             section.classList.toggle('expanded');
//         });
//     });

//     // Like Button Functionality
//     document.querySelectorAll('.like-button').forEach(button => {
//         button.addEventListener('click', function() {
//             const matchId = this.dataset.matchId;
//             const predictionId = this.dataset.predictionId;
//             const userId = this.dataset.userId;

//             if (userId === '0') {
//                 alert('Please log in to like a prediction.');
//                 return;
//             }

//             this.disabled = true;
//             this.classList.add('loading');

//             fetch(`/like/${matchId}/${predictionId}/`, {
//                 method: 'POST',
//                 headers: {
//                     'Content-Type': 'application/json',
//                     'X-CSRFToken': '{{ csrf_token }}'
//                 }
//             })
//             .then(response => response.json())
//             .then(data => {
//                 this.disabled = false;
//                 this.classList.remove('loading');
//                 if (data.success) {
//                     const counts = data.likes_count || {};
//                     document.querySelectorAll(`[data-match-id="${matchId}"]`).forEach(btn => {
//                         const predId = btn.dataset.predictionId;
//                         const text = btn.textContent.split(' (')[0];
//                         btn.textContent = `${text} (${counts[predId] || 0})`;
//                         btn.classList.remove('liked');
//                         if ((data.action === 'liked' || data.action === 'switched') && predId == predictionId) {
//                             btn.classList.add('liked');
//                         }
//                     });
//                     alert(`Prediction ${data.action}!`);
//                 } else {
//                     alert(`${data.action}`);
//                 }
//             })
//             .catch(error => {
//                 this.disabled = false;
//                 this.classList.remove('loading');
//                 console.error('Error:', error);
//                 alert('Error: Failed to connect to server.');
//             });
//         });
//     });


//     // Simple chart placeholder animation (for analytics)
//     const charts = document.querySelectorAll('.chart-placeholder');
//     charts.forEach(chart => {
//         chart.addEventListener('click', () => {
//             chart.textContent = 'Chart loading...';
//             setTimeout(() => {
//                 chart.textContent = 'Interactive Chart Here (e.g., Chart.js)';
//             }, 1000);
//         });
//     });
// });


// document.addEventListener('DOMContentLoaded', function() {
//     // Sidebar Toggle Functionality
//     const filterToggle = document.getElementById('filter-toggle');
//     const sidebar = document.getElementById('filter-sidebar');
//     const sidebarClose = document.getElementById('sidebar-close');
//     const overlay = document.getElementById('sidebar-overlay');

//     function openSidebar() {
//         sidebar.classList.add('open');
//         overlay.classList.add('open');
//         document.body.classList.add('sidebar-open');
//     }

//     function closeSidebar() {
//         sidebar.classList.remove('open');
//         overlay.classList.remove('open');
//         document.body.classList.remove('sidebar-open');
//     }

//     if (filterToggle) {
//         filterToggle.addEventListener('click', openSidebar);
//     }

//     if (sidebarClose) {
//         sidebarClose.addEventListener('click', closeSidebar);
//     }

//     if (overlay) {
//         overlay.addEventListener('click', closeSidebar);
//     }

//     // Dropdown Toggle for Filters
//     document.querySelectorAll('.filter-header').forEach(header => {
//         header.addEventListener('click', function() {
//             const section = this.parentElement;
//             section.classList.toggle('expanded');
//         });
//     });

//     // Like Button Functionality
//     document.querySelectorAll('.like-button').forEach(button => {
//         button.addEventListener('click', function() {
//             const matchId = this.dataset.matchId;
//             const predictionId = this.dataset.predictionId;
//             const userId = this.dataset.userId;

//             if (userId === '0') {
//                 alert('Please log in to like a prediction.');
//                 return;
//             }

//             this.disabled = true;
//             this.classList.add('loading');

//             const csrfToken = document.querySelector('meta[name="csrf-token"]').getAttribute('content');
//             fetch(`/like/${matchId}/${predictionId}/`, {
//                 method: 'POST',
//                 headers: {
//                     'Content-Type': 'application/json',
//                     'X-CSRFToken': csrfToken
//                 }
//             })
//             .then(response => {
//                 if (!response.ok) {
//                     throw new Error(`HTTP error! Status: ${response.status}`);
//                 }
//                 return response.json();
//             })
//             .then(data => {
//                 this.disabled = false;
//                 this.classList.remove('loading');
//                 if (data.success) {
//                     const counts = data.likes_count || {};
//                     document.querySelectorAll(`[data-match-id="${matchId}"]`).forEach(btn => {
//                         const predId = btn.dataset.predictionId;
//                         const text = btn.textContent.split(' (')[0];
//                         btn.textContent = `${text} (${counts[predId] || 0})`;
//                         btn.classList.remove('liked');
//                         if ((data.action === 'liked' || data.action === 'switched') && predId == predictionId) {
//                             btn.classList.add('liked');
//                         }
//                     });
//                     alert(`Prediction ${data.action}!`);
//                 } else {
//                     alert(`${data.action}`);
//                 }
//             })
//             .catch(error => {
//                 this.disabled = false;
//                 this.classList.remove('loading');
//                 console.error('Error:', error);
//                 alert(`Error: ${error.message}`);
//             });
//         });
//     });

//     // Simple chart placeholder animation (for analytics)
//     const charts = document.querySelectorAll('.chart-placeholder');
//     charts.forEach(chart => {
//         chart.addEventListener('click', () => {
//             chart.textContent = 'Chart loading...';
//             setTimeout(() => {
//                 chart.textContent = 'Interactive Chart Here (e.g., Chart.js)';
//             }, 1000);
//         });
//     });
// });