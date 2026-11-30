const CACHE_NAME = 'az104-hub-v23';
const ASSETS = [
  './',
  './index.html',
  './final_exam_eve_master_review.html',
  './exam_simulator.html',
  './exam_questions_errors_6.js',
  './exam_questions_errors_5.js',
  './exam_questions_errors_3_and_4.js',
  './exam_questions_exam1.js',
  './exam_questions_exam2.js',
  './exam_questions_exam3.js',
  './exam_engine.js',
  './error_journal.html',
  './exam6_master_error_guide.html',
  './exam5_master_error_guide.html',
  './combined_exam3_and_exam4_master_error_guide.html',
  './questions_1_to_90_exam4_master_guide.html',
  './questions_1_to_88_exam3_master_guide.html',
  './app_service_deployment_and_auth_master_guide.html',
  './azure_abac_role_assignment_conditions_master_guide.html',
  './questions_11_to_60_master_guide.html',
  './questions_11_to_90_fast_track_guide.html',
  './council-report-20261112-120650.html',
  './azure_placement_and_boundary_matrix.html',
  './azcopy_master_guide.html',
  './entra-id-master-architecture-and-governance.html',
  './council-report-2026-11-07-exams-vs-labs.html',
  './council-report-2026-11-07-bicep-endpoints.html',
  './manifest.json',
  './icon-192.png',
  './icon-512.png'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS))
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) => {
      return Promise.all(
        keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))
      );
    })
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  // Network first, falling back to cache
  event.respondWith(
    fetch(event.request)
      .then((response) => {
        if (response && response.status === 200) {
          const responseClone = response.clone();
          caches.open(CACHE_NAME).then((cache) => {
            cache.put(event.request, responseClone);
          });
        }
        return response;
      })
      .catch(() => caches.match(event.request))
  );
});
