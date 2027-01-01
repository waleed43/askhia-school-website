// Gallery filters and lightbox
(function () {
  var grid = document.getElementById('gallery-grid');
  if (!grid) return;
  var items = Array.prototype.slice.call(grid.querySelectorAll('.gallery-item'));
  var buttons = Array.prototype.slice.call(document.querySelectorAll('.filter'));
  var status = document.getElementById('gallery-status');
  buttons.forEach(function (b) {
    b.addEventListener('click', function () {
      var f = b.getAttribute('data-filter');
      var shown = 0;
      buttons.forEach(function (x) { var on = x === b; x.classList.toggle('is-active', on); x.setAttribute('aria-pressed', String(on)); });
      items.forEach(function (it) {
        var show = f === 'All' || it.getAttribute('data-cat') === f;
        it.hidden = !show;
        if (show) shown++;
      });
      if (status) status.textContent = shown + ' photo' + (shown === 1 ? '' : 's') + ' shown' + (f === 'All' ? '' : ' in ' + f) + '.';
    });
  });

  var dlg = document.getElementById('lightbox');
  var img = document.getElementById('lightbox-img');
  var cap = document.getElementById('lightbox-caption');
  var lastFocus = null;
  grid.addEventListener('click', function (e) {
    var btn = e.target.closest('.gallery-btn');
    if (!btn || !dlg) return;
    lastFocus = btn;
    var caption = btn.getAttribute('data-caption');
    img.src = btn.getAttribute('data-full');
    img.alt = btn.querySelector('img').alt;
    cap.textContent = caption;
    if (typeof dlg.showModal === 'function') dlg.showModal();
    else dlg.setAttribute('open', '');
  });
  if (dlg) {
    dlg.querySelector('.lightbox-close').addEventListener('click', function () { dlg.close ? dlg.close() : dlg.removeAttribute('open'); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('close', function () { if (lastFocus) lastFocus.focus(); });
  }
})();
