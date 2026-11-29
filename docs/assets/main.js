// Mobile menu
const btn = document.querySelector('.menu-btn');
const nav = document.querySelector('.nav');
if (btn) btn.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  btn.setAttribute('aria-expanded', open);
});

// Appointment form -> WhatsApp message (no backend needed)
const form = document.getElementById('book');
if (form) form.addEventListener('submit', (e) => {
  e.preventDefault();
  const d = new FormData(form);
  const text = `Appointment request%0AName: ${d.get('name')}%0APhone: ${d.get('phone')}%0APreferred date: ${d.get('date') || '-'}%0AReason: ${d.get('reason')}%0AMessage: ${d.get('message') || '-'}`;
  window.open(`https://wa.me/${form.dataset.whatsapp}?text=${text.replace(/ /g, '%20')}`, '_blank');
});
