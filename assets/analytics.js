/* ===== 방문·학습 분석: Google Analytics 4 + Microsoft Clarity (모든 페이지가 함께 씀) =====
   - 실제 도메인(english800.kr)에서만 불러온다. localhost·미리보기 주소에서는 아무 요청도 보내지 않는다.
   - 화면 코드는 window.e800Track('이벤트이름', { 값 })으로 학습 진도·이탈 지점을 보낸다.
     이벤트에는 문항 ID·개수·정답 여부처럼 학습 진행을 나타내는 값만 담고,
     이용자가 입력한 글자나 개인정보는 보내지 않는다.
   - 같은 이벤트를 Microsoft Clarity에도 clarity('event', 이름)로 보낸다.
   - 학습 기록(localStorage)은 그대로 기기에만 남는다. */
(function () {
  'use strict';
  var GA_ID = 'G-X0B5K2WQZN';       // GA4 > english800.kr 웹 데이터 스트림
  var CLARITY_ID = 'zvrxc8vgc4';    // Microsoft Clarity > english800.kr 프로젝트
  var live = /(^|\.)english800\.kr$/.test(location.hostname);
  if (!live) {
    window.e800Track = function (name, params) { if (window.console && console.debug) console.debug('[e800]', name, params || {}); };
    return;
  }
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { window.dataLayer.push(arguments); };
  window.gtag('js', new Date());
  window.gtag('config', GA_ID, { anonymize_ip: true });
  var g = document.createElement('script');
  g.async = true;
  g.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(GA_ID);
  document.head.appendChild(g);
  // Microsoft Clarity 표준 설치 코드
  (function (c, l, a, r, i) {
    c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
    var t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i;
    var y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
  })(window, document, 'clarity', 'script', CLARITY_ID);
  window.e800Track = function (name, params) {
    try { window.gtag('event', name, params || {}); } catch (e) {}
    // Clarity에도 같은 이벤트 이름을 남겨 세션 기록에서 학습 전환 지점을 본다.
    try { if (typeof window.clarity === 'function') window.clarity('event', name); } catch (e) {}
  };
})();
