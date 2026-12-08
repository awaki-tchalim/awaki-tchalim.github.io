(function () {
  'use strict';

  var root = document.documentElement;
  var RECAPTCHA_KEY = '6LdAcUIuAAAAAOK2lrZJtkwKOZHRw4fI9PDs9EbF';
  var CONTACT_URL = 'https://awaki.tchalim.dev/contact.php';

  /* ---------- Langue ---------- */
  var TITLES = {
    en: 'Awaki Tchalim, senior full-stack engineer (Laravel, Vue.js)',
    fr: 'Awaki Tchalim, développeur full-stack senior (Laravel, Vue.js)'
  };
  function lang() { return root.getAttribute('data-lang') === 'fr' ? 'fr' : 'en'; }
  function setLang(l) {
    root.setAttribute('data-lang', l);
    root.lang = l;
    document.title = TITLES[l];
    document.querySelectorAll('[data-set-lang]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.getAttribute('data-set-lang') === l));
    });
    try { localStorage.setItem('at-lang', l); } catch (e) { /* stockage indisponible */ }
  }
  document.querySelectorAll('[data-set-lang]').forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.getAttribute('data-set-lang')); });
  });
  setLang(lang());

  /* ---------- Formulaire de contact ---------- */
  var form = document.getElementById('contact-form');
  if (!form) return;
  var msg = document.getElementById('form-msg');
  var btn = document.getElementById('f-submit');

  var TEXT = {
    en: {
      missing: 'Please fill in your name, a valid email and a message.',
      captcha: 'The anti-spam check could not load. Disable your blocker for this page, or write to awaki@tchalim.dev.',
      sending: 'Sending…',
      ok: 'Message sent. Thank you, I will get back to you.',
      server: 'The message could not be sent. Please write to awaki@tchalim.dev.',
      network: 'Network error. Check your connection, or write to awaki@tchalim.dev.'
    },
    fr: {
      missing: 'Indiquez votre nom, un e-mail valide et un message.',
      captcha: "La vérification anti-spam n'a pas pu se charger. Désactivez votre bloqueur pour cette page, ou écrivez à awaki@tchalim.dev.",
      sending: 'Envoi…',
      ok: 'Message envoyé. Merci, je reviens vers vous.',
      server: "Le message n'a pas pu être envoyé. Écrivez à awaki@tchalim.dev.",
      network: 'Erreur réseau. Vérifiez votre connexion, ou écrivez à awaki@tchalim.dev.'
    }
  };
  function say(key, kind, override) {
    msg.textContent = override || TEXT[lang()][key];
    msg.className = 'form-msg ' + (kind || '');
  }

  // reCAPTCHA v3 n'est chargé que lorsque le visiteur commence à remplir le formulaire.
  var recaptchaLoading = null;
  function loadRecaptcha() {
    if (!recaptchaLoading) {
      recaptchaLoading = new Promise(function (resolve, reject) {
        var s = document.createElement('script');
        s.src = 'https://www.google.com/recaptcha/api.js?render=' + RECAPTCHA_KEY;
        s.async = true;
        s.onload = resolve;
        s.onerror = function () { recaptchaLoading = null; reject(new Error('recaptcha')); };
        document.head.appendChild(s);
      });
    }
    return recaptchaLoading;
  }
  function token() {
    return loadRecaptcha().then(function () {
      return new Promise(function (resolve, reject) {
        var timer = setTimeout(function () { reject(new Error('recaptcha timeout')); }, 10000);
        window.grecaptcha.ready(function () {
          window.grecaptcha.execute(RECAPTCHA_KEY, { action: 'submit' }).then(function (t) {
            clearTimeout(timer);
            resolve(t);
          }, reject);
        });
      });
    });
  }
  form.addEventListener('focusin', function () { loadRecaptcha().catch(function () {}); }, { once: true });

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var name = form.elements.name.value.trim();
    var email = form.elements.email.value.trim();
    var message = form.elements.message.value.trim();
    if (!name || !message || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { say('missing', 'err'); return; }

    btn.disabled = true;
    say('sending', '');
    token().then(function (t) {
      var data = new FormData();
      data.append('name', name);
      data.append('email', email);
      data.append('subject', form.elements.subject.value.trim() || 'Portfolio Contact');
      data.append('message', message);
      data.append('g-recaptcha-response', t);
      data.append('lang', lang());
      return fetch(CONTACT_URL, { method: 'POST', body: data }).then(function (r) { return r.json(); }).then(function (res) {
        if (res && res.success) { say('ok', 'ok'); form.reset(); }
        else say('server', 'err', res && res.message);
      }, function () { say('network', 'err'); });
    }, function () { say('captcha', 'err'); }).then(function () { btn.disabled = false; });
  });
})();
