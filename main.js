(() => {
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.nav-links');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    nav.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
      nav.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    }));
  }
  document.querySelectorAll('[data-year]').forEach(el => el.textContent = new Date().getFullYear());

  // GitHub Pages is static hosting. This form opens the visitor's email app.
  // Replace the address below with your real business email before launch.
  const form = document.querySelector('#contact-form');
  if (form) {
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      const data = new FormData(form);
      const email = 'hello@nexagrowthai.example'; // TODO: replace with your email
      const subject = encodeURIComponent('New enquiry from NexaGrowth AI website');
      const body = encodeURIComponent(
        `Name: ${data.get('name')}\nEmail: ${data.get('email')}\nCompany: ${data.get('company') || 'Not provided'}\nService: ${data.get('service')}\n\nMessage:\n${data.get('message')}`
      );
      document.querySelector('#form-status').textContent =
        'Your email app will open with the enquiry details. Please replace the demo email address before publishing.';
      window.location.href = `mailto:${email}?subject=${subject}&body=${body}`;
    });
  }
})();
