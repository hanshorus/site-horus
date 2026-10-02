(function () {
  var header = document.querySelector('.site-header');
  var nav = document.getElementById('menu');
  var toggle = document.querySelector('.menu-toggle');

  // Sombra no cabeçalho ao rolar
  function onScroll() { header.classList.toggle('scrolled', window.scrollY > 10); }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Menu mobile
  function setMenu(open) {
    nav.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? toggle.dataset.labelClose : toggle.dataset.labelOpen);
    document.body.style.overflow = open ? 'hidden' : '';
  }
  toggle.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
  nav.querySelectorAll('a').forEach(function (a) {
    a.addEventListener('click', function () { setMenu(false); });
  });
  window.addEventListener('resize', function () { if (window.innerWidth > 1024) setMenu(false); });

  // Submenus no mobile
  nav.querySelectorAll('.sub-toggle').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var li = btn.parentElement;
      var open = !li.classList.contains('open');
      li.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', String(open));
    });
  });

  // Animação de entrada
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('visible'); io.unobserve(entry.target); }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('visible'); });
  }

  // Sub navegação com item ativo (página de diferenciais)
  var subLinks = document.querySelectorAll('.subnav a');
  if (subLinks.length && 'IntersectionObserver' in window) {
    var subIo = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        subLinks.forEach(function (a) { a.classList.toggle('active', a.getAttribute('href') === '#' + entry.target.id); });
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    subLinks.forEach(function (a) {
      var target = document.querySelector(a.getAttribute('href'));
      if (target) subIo.observe(target);
    });
  }

  // Player de vídeos (multimídia): carrega o YouTube só ao clicar
  var frame = document.getElementById('video-frame');
  if (frame) {
    var titleEl = document.getElementById('video-title');
    var dateEl = document.getElementById('video-date');
    var play = function (id, autoplay) {
      frame.dataset.video = id;
      frame.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + id + (autoplay ? '?autoplay=1' : '') +
        '" title="' + titleEl.textContent.replace(/"/g, '&quot;') + '" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
    };
    frame.addEventListener('click', function (e) {
      if (e.target.closest('.video-poster')) play(frame.dataset.video, true);
    });
    document.querySelectorAll('.video-card').forEach(function (card) {
      card.addEventListener('click', function () {
        document.querySelectorAll('.video-card').forEach(function (c) { c.classList.toggle('is-active', c === card); });
        titleEl.textContent = card.dataset.title;
        dateEl.textContent = card.dataset.date;
        play(card.dataset.video, true);
        if (window.innerWidth <= 1024) frame.scrollIntoView({ behavior: 'smooth', block: 'center' });
      });
    });
  }

  // Pausar / retomar o carrossel de clientes
  var marqueeBtn = document.querySelector('.marquee-toggle');
  if (marqueeBtn) {
    var wrap = document.querySelector('.marquee-wrap');
    var label = marqueeBtn.querySelector('span');
    marqueeBtn.addEventListener('click', function () {
      var paused = marqueeBtn.getAttribute('aria-pressed') !== 'true';
      marqueeBtn.setAttribute('aria-pressed', String(paused));
      wrap.classList.toggle('is-paused', paused);
      label.textContent = paused ? marqueeBtn.dataset.labelPlay : marqueeBtn.dataset.labelPause;
    });
  }

  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
