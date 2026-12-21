/* Informative e banner dei cookie di iubenda (Privacy Controls and Cookie Solution).
   Sono quelli del sito precedente: sito 3056117, una privacy e cookie policy per lingua.
   Va caricato per primo nell'head di ogni pagina, prima di qualsiasi strumento di misurazione.
   - window.INFORMATIVA: indirizzo delle informative, usato dal piè di pagina e dai consensi dei moduli
     (la cookie policy è lo stesso indirizzo seguito da /cookie-policy);
   - il banner chiede il consenso alla prima visita; si riapre con il link «Impostazioni cookie» del piè di pagina.
   Testi del banner e delle informative si modificano dal pannello di iubenda, non da qui. */
(function () {
  var POLICY = { it: 30980638, en: 39090658, de: 13679441 };
  var lingua = (document.documentElement.lang || 'it').slice(0, 2);
  if (!POLICY[lingua]) lingua = 'it';

  window.INFORMATIVA = {};
  for (var l in POLICY) window.INFORMATIVA[l] = 'https://www.iubenda.com/privacy-policy/' + POLICY[l];

  window._iub = window._iub || [];
  window._iub.csConfiguration = {
    siteId: 3056117,
    cookiePolicyId: POLICY[lingua],
    lang: lingua,
    consentOnContinuedBrowsing: false,
    perPurposeConsent: true,
    reloadOnConsent: false,
    enableRemoteConsent: true,
    askConsentAtCookiePolicyUpdate: true,
    floatingPreferencesButtonDisplay: false,
    whitelabel: true,
    banner: {
      position: 'float-bottom-center',
      listPurposes: true,
      acceptButtonDisplay: true,
      rejectButtonDisplay: true,
      customizeButtonDisplay: true,
      backgroundColor: '#FFFFFF',
      textColor: '#000000',
      acceptButtonColor: '#A4382E',
      acceptButtonCaptionColor: '#FFFFFF',
      rejectButtonColor: '#A4382E',
      rejectButtonCaptionColor: '#FFFFFF',
      customizeButtonColor: '#EBC6A4',
      customizeButtonCaptionColor: '#A4382E',
    },
  };

  var s = document.createElement('script');
  s.async = true;
  s.charset = 'UTF-8';
  s.src = 'https://cdn.iubenda.com/cs/iubenda_cs.js';
  document.head.appendChild(s);
})();
