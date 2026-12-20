// Google Analytics 4 for every public page. Uses the Digiwaxx.com web stream, so
// promote.digiwaxx.com shows up next to the main site. In reports, filter by
// hostname to see this site alone. The ID is public, it is not a secret.
(function () {
  'use strict';
  var ID = 'G-C33FE2G8N6';
  if (location.hostname !== 'promote.digiwaxx.com') return; // no test or preview traffic
  window.__siteGaId = ID;
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  // Measurement only, no ad cookies. In Europe no analytics cookie is set either,
  // because the site has no consent banner to ask with.
  window.gtag('consent', 'default', {
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'granted'
  });
  window.gtag('consent', 'default', {
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied',
    region: ['AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE', 'IT', 'LV', 'LT',
      'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE', 'IS', 'LI', 'NO', 'GB', 'CH']
  });
  window.gtag('js', new Date());
  window.gtag('config', ID);

  // Count what matters: saved forms, PayPal starts and phone taps. Only the page
  // and the kind of form are sent, never anything a visitor typed.
  var FORMS = {
    '/api/leads': ['generate_lead', 'record_submission'],
    '/api/campaign-leads': ['generate_lead', 'inquiry'],
    '/api/paypal-click': ['begin_checkout', 'order'],
    '/api/assets': ['submit_music_links', 'music_links']
  };
  var send = window.fetch;
  window.fetch = function (input, init) {
    var sent = send.apply(this, arguments);
    try {
      var url = new URL(typeof input === 'string' ? input : input.url || String(input), location.href);
      var hit = url.origin === location.origin && init && String(init.method).toUpperCase() === 'POST' && FORMS[url.pathname];
      if (hit) {
        sent.then(function (res) {
          if (res.ok) window.gtag('event', hit[0], { form_type: hit[1], transport_type: 'beacon' });
        }, function () {});
      }
    } catch (e) { /* counting must never break a form */ }
    return sent;
  };
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="tel:"]');
    if (a) window.gtag('event', 'phone_tap', { transport_type: 'beacon' });
  });

  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
  document.head.appendChild(s);
})();
