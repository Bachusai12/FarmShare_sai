document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.form-control,.form-select').forEach(el => {
    if (!el.classList.contains('form-control-plaintext')) el.classList.add('form-control');
  });
});
