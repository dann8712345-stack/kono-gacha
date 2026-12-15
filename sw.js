/* 코노 갸차 서비스 워커: 홈 화면 앱이 인터넷이 약해도 열리도록 같은 사이트 파일을 캐시한다.
   새 파일은 먼저 네트워크에서 받고(항상 최신 곡 목록), 실패하면 캐시에서 꺼낸다.
   캐시 이름(VER)을 바꾸면 이전 캐시는 지워진다. */
const VER = "kono-v3";
const CORE = ["./", "index.html", "songs.txt", "manifest.webmanifest", "icon-512.png", "apple-touch-icon.png"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(VER).then((c) => c.addAll(CORE)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys()
      .then((ks) => Promise.all(ks.filter((k) => k !== VER).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  const u = new URL(e.request.url);
  /* 음원 검색(iTunes·Deezer)과 글꼴은 가로채지 않는다 */
  if (e.request.method !== "GET" || u.origin !== self.location.origin) return;
  e.respondWith(
    fetch(e.request)
      .then((r) => {
        if (r.ok) {
          const copy = r.clone();
          caches.open(VER).then((c) => c.put(e.request, copy));
        }
        return r;
      })
      .catch(() => caches.match(e.request).then((m) => m || caches.match("index.html")))
  );
});
