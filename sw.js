/* Rep English 오프라인 캐시: 항상 네트워크를 먼저 쓰고(최신 반영), 실패할 때만 저장본 사용 */
const CACHE = "rep-english-v54";
const CORE = [
  "./", "./index.html", "./config.js", "./manifest.webmanifest",
  "./icons/icon-192.png", "./icons/icon-512.png", "./icons/apple-touch-icon.png", "./icons/favicon-32.png",
  "./data/daily.txt", "./data/travel.txt", "./data/business.txt",
  "./data/swap-daily.txt", "./data/swap-travel.txt", "./data/swap-business.txt",
  "./data/forms-daily.txt", "./data/forms-travel.txt", "./data/forms-business.txt",
  "./img/3d/1f3a7.webp", "./img/3d/1f3e5.webp", "./img/3d/1f44b.webp", "./img/3d/1f454.webp", "./img/3d/1f48a.webp", "./img/3d/1f4ac.webp", "./img/3d/1f4bb.webp", "./img/3d/1f4bc.webp", "./img/3d/1f4c4.webp", "./img/3d/1f4ca.webp", "./img/3d/1f4de.webp", "./img/3d/1f4f1.webp", "./img/3d/1f5fa-fe0f.webp", "./img/3d/1f604.webp", "./img/3d/1f91d.webp", "./img/3d/1f942.webp", "./img/3d/1f950.webp", "./img/3d/1f9f3.webp", "./img/3d/1fa7a.webp", "./img/3d/2615.webp", "./img/3d/2708-fe0f.webp",
  "./data/minpairs.txt", "./data/rp-daily.json", "./data/rp-travel.json", "./data/rp-business.json", "./data/rp-phone.json", "./data/rp-smalltalk.json", "./data/rp-medical.json", "./data/rp-career.json", "./data/talk-daily.txt", "./data/talk-travel.txt", "./data/talk-business.txt", "./data/talk-phone.txt", "./data/talk-smalltalk.txt", "./data/talk-medical.txt", "./data/talk-career.txt",
  "./data/career.txt", "./data/swap-career.txt", "./data/forms-career.txt",
  "./data/medical.txt", "./data/swap-medical.txt", "./data/forms-medical.txt",
  "./data/smalltalk.txt", "./data/swap-smalltalk.txt", "./data/forms-smalltalk.txt",
  "./data/phone.txt", "./data/swap-phone.txt", "./data/forms-phone.txt"
];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  const isFont = url.hostname === "fonts.googleapis.com" || url.hostname === "fonts.gstatic.com";
  if (url.origin !== self.location.origin && !isFont) return;
  e.respondWith(
    fetch(req).then(res => {
      if (res && (res.ok || res.type === "opaque")) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
      return res;
    }).catch(() => caches.match(req, { ignoreSearch: true }).then(r => r || caches.match("./index.html")))
  );
});

/* 학습 알림·관리자 공지 푸시: 서버가 보낸 제목·내용을 표시 (본문이 없으면 기본 문구). 공지는 학습 알림을 덮어쓰지 않게 태그를 따로 씀 */
self.addEventListener("push", e => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch (_) {}
  e.waitUntil(self.registration.showNotification(d.title || "Rep English", {
    body: d.body || "오늘의 영어 문장 연습할 시간이에요. 10분이면 충분해요!",
    icon: "icons/icon-192.png", badge: "icons/icon-192.png", tag: d.tag === "rep-notice" ? "rep-notice" : "rep-remind", renotify: true,
    data: { url: d.url || self.registration.scope }
  }));
});
self.addEventListener("notificationclick", e => {
  e.notification.close();
  const url = (e.notification.data && e.notification.data.url) || self.registration.scope;
  e.waitUntil(self.clients.matchAll({ type: "window", includeUncontrolled: true }).then(list => {
    for (const c of list) if (c.url.startsWith(self.registration.scope) && "focus" in c) return c.focus();
    return self.clients.openWindow(url);
  }));
});
