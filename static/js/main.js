// Navbar scroll effect
const navbar = document.getElementById('navbar');
if (navbar) {
  window.addEventListener('scroll', () => {
    navbar.classList.toggle('scrolled', window.scrollY > 20);
  }, { passive: true });
}

// Mobile menu toggle
const mobileMenuBtn = document.getElementById('mobileMenuBtn');
const mobileMenu = document.getElementById('mobileMenu');
if (mobileMenuBtn && mobileMenu) {
  mobileMenuBtn.addEventListener('click', () => {
    mobileMenu.classList.toggle('open');
    const spans = mobileMenuBtn.querySelectorAll('span');
    const isOpen = mobileMenu.classList.contains('open');
    spans[0].style.transform = isOpen ? 'rotate(45deg) translate(5px, 5px)' : '';
    spans[1].style.opacity = isOpen ? '0' : '';
    spans[2].style.transform = isOpen ? 'rotate(-45deg) translate(5px, -5px)' : '';
  });
}

// Close mobile menu on outside click
document.addEventListener('click', (e) => {
  if (mobileMenu && mobileMenuBtn) {
    if (!mobileMenu.contains(e.target) && !mobileMenuBtn.contains(e.target)) {
      mobileMenu.classList.remove('open');
    }
  }
});

// Lazy load image fallback
document.querySelectorAll('img').forEach(img => {
  img.addEventListener('error', function () {
    this.style.display = 'none';
    const ph = this.closest('.game-thumb, .featured-thumb, .sidebar-thumb');
    if (ph) {
      const title = ph.closest('article, a')?.querySelector('.game-title, h3, .sidebar-game-title')?.textContent?.trim();
      const placeholder = document.createElement('div');
      placeholder.className = 'thumb-placeholder';
      placeholder.innerHTML = `<span>${title ? title[0].toUpperCase() : '?'}</span>`;
      ph.appendChild(placeholder);
    }
  });
});

// Animate section entries with IntersectionObserver
const animStyle = document.createElement('style');
animStyle.textContent = `
  .anim-in { opacity: 0; transform: translateY(20px); transition: opacity 0.45s ease, transform 0.45s ease; }
  .anim-in.visible { opacity: 1; transform: none; }
  .game-card.anim-in, .featured-card.anim-in, .cat-showcase-card.anim-in, .sidebar-game-card.anim-in {
    opacity: 0; transform: translateY(16px) scale(0.98);
  }
`;
document.head.appendChild(animStyle);

const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry, i) => {
    if (entry.isIntersecting) {
      const el = entry.target;
      const delay = el.dataset.delay || 0;
      setTimeout(() => el.classList.add('visible'), delay);
      observer.unobserve(el);
    }
  });
}, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });

function initAnimations() {
  document.querySelectorAll('.game-card, .featured-card, .cat-showcase-card').forEach((el, i) => {
    el.classList.add('anim-in');
    el.dataset.delay = Math.min(i % 8, 7) * 40;
    observer.observe(el);
  });
}
initAnimations();

// Search autocomplete hint
const searchInput = document.querySelector('.nav-search-input');
if (searchInput) {
  searchInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') {
      e.target.closest('form').submit();
    }
  });
}
