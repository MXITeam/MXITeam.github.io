(() => {
  const button = document.querySelector('.theme-toggle');
  const zh = document.documentElement.lang === 'zh-CN';
  function updateTheme() {
    const light = document.documentElement.dataset.theme === 'light';
    button.setAttribute('aria-pressed', String(light));
    button.setAttribute('aria-label', zh ? (light ? '切换深色主题' : '切换浅色主题') : (light ? 'Switch to dark theme' : 'Switch to light theme'));
    document.querySelector('meta[name="theme-color"]').content = light ? '#ffffff' : '#050709';
  }
  button.addEventListener('click', () => {
    const theme = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
    document.documentElement.dataset.theme = theme;
    try { localStorage.setItem('mxi-theme', theme); } catch (_) {}
    updateTheme();
  });
  updateTheme();
  const contents = document.querySelector('.contents');
  const toggle = contents.querySelector('.contents-toggle');
  const links = [...contents.querySelectorAll('a')];
  function closeContents() {
    contents.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
  }
  toggle.addEventListener('click', () => {
    toggle.setAttribute('aria-expanded', String(contents.classList.toggle('open')));
  });
  links.forEach(link => link.addEventListener('click', closeContents));
  contents.addEventListener('keydown', event => {
    if (event.key === 'Escape') { closeContents(); toggle.focus(); }
  });
  const sections = links.map(link => document.querySelector(link.hash));
  let pending = false;
  function updateContents() {
    let current = sections[0];
    for (const section of sections) {
      if (section.getBoundingClientRect().top <= 150) current = section;
    }
    links.forEach(link => {
      const active = link.hash === '#' + current.id;
      link.classList.toggle('active', active);
      if (active) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
    pending = false;
  }
  window.addEventListener('scroll', () => {
    if (!pending) { pending = true; requestAnimationFrame(updateContents); }
  }, { passive: true });
  window.addEventListener('resize', updateContents);
  updateContents();
  const videos = [...document.querySelectorAll('video')];
  videos.forEach(video => video.addEventListener('play', () => {
    videos.forEach(other => { if (other !== video) other.pause(); });
  }));
})();
