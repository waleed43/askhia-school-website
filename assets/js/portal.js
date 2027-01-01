// Eduportal placeholder: the link is not available yet
(function () {
  document.querySelectorAll('[data-placeholder-link]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      var note = document.getElementById('eduportal-note');
      if (note) { note.setAttribute('tabindex', '-1'); note.focus(); }
    });
  });
})();
