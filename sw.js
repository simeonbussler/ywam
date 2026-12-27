// Ohne fetch-Handler: alles unter /ywam/ kommt direkt aus dem Netz. Weil dieser Bereich
// genauer ist als "/", fängt ein Service Worker einer anderen App die Seite dann nicht mehr ab.
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil(self.clients.claim()));
