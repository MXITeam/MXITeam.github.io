(() => {
  const button = document.querySelector('.theme-toggle');
  const zh = document.documentElement.lang === 'zh-CN';
  function updateTheme() {
    const light = document.documentElement.dataset.theme === 'light';
    button.setAttribute('aria-pressed', String(light));
    button.setAttribute('aria-label', zh ? (light ? '切换深色主题' : '切换浅色主题') : (light ? 'Switch to dark theme' : 'Switch to light theme'));
    document.querySelector('meta[name="theme-color"]').content = light ? '#ffffff' : '#000000';
  }
  button.addEventListener('click', () => {
    const theme = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
    document.documentElement.dataset.theme = theme;
    try { localStorage.setItem('mxi-theme', theme); } catch (_) {}
    updateTheme();
  });
  updateTheme();
  const videos = [...document.querySelectorAll('video')];
  videos.forEach(video => video.addEventListener('play', () => {
    videos.forEach(other => { if (other !== video) other.pause(); });
  }));
})();
