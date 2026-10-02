(function () {
  document.documentElement.classList.add('js');

  var header = document.querySelector('.site-header');
  var nav = document.getElementById('menu');
  var toggle = document.querySelector('.menu-toggle');

  // Header com fundo ao rolar
  function onScroll() { header.classList.toggle('scrolled', window.scrollY > 20); }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Menu mobile
  function setMenu(open) {
    nav.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
    document.body.style.overflow = open ? 'hidden' : '';
  }
  toggle.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
  nav.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });

  // Animação de entrada
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('visible'); io.unobserve(entry.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('visible'); });
  }

  // Link ativo no menu conforme a seção visível
  var links = nav.querySelectorAll('ul a');
  var sections = Array.prototype.map.call(links, function (a) { return document.querySelector(a.getAttribute('href')); });
  if ('IntersectionObserver' in window) {
    var navIo = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        links.forEach(function (a) { a.classList.toggle('active', a.getAttribute('href') === '#' + entry.target.id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sections.forEach(function (s) { if (s) navIo.observe(s); });
  }

  // Formulário de contato: valida e abre o cliente de e-mail
  var form = document.getElementById('contact-form');
  var note = form.querySelector('.form-note');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var ok = true;
    form.querySelectorAll('[required]').forEach(function (field) {
      var valid = field.value.trim() !== '' && (field.type !== 'email' || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(field.value));
      field.classList.toggle('invalid', !valid);
      if (!valid) ok = false;
    });
    if (!ok) {
      note.textContent = 'Preencha nome, e-mail válido e mensagem.';
      note.classList.add('error');
      return;
    }
    var d = new FormData(form);
    var body = [
      'Nome: ' + d.get('nome'),
      'Empresa: ' + d.get('empresa'),
      'E-mail: ' + d.get('email'),
      'Telefone: ' + d.get('telefone'),
      '',
      d.get('mensagem')
    ].join('\n');
    window.location.href = 'mailto:horus@horusgrp.com.br?subject=' +
      encodeURIComponent('[Site] ' + d.get('assunto')) + '&body=' + encodeURIComponent(body);
    note.classList.remove('error');
    note.textContent = 'Abrimos seu aplicativo de e-mail para concluir o envio. Obrigado!';
  });

  document.getElementById('ano').textContent = new Date().getFullYear();
})();
