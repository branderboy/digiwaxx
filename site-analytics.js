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
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
  document.head.appendChild(s);
})();
