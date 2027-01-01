// Loads notices from notices.json
(function () {
  var box = document.getElementById('notices');
  if (!box) return;
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  fetch('notices.json', { cache: 'no-cache' })
    .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(function (data) {
      var list = Array.isArray(data) ? data : (data.notices || []);
      if (!list.length) { box.innerHTML = '<p>There are no notices at the moment.</p>'; return; }
      box.innerHTML = list.map(function (n) {
        var meta = [];
        if (n.sample) meta.push('<span class="badge-sample">Sample notice: to be updated by the school</span>');
        if (n.date) meta.push('<span>' + esc(n.date) + '</span>');
        if (n.category) meta.push('<span>' + esc(n.category) + '</span>');
        return '<article class="notice">' + (meta.length ? '<div class="notice-meta">' + meta.join('') + '</div>' : '') +
          '<h2>' + esc(n.title) + '</h2><p>' + esc(n.body) + '</p></article>';
      }).join('');
    })
    .catch(function () {
      box.innerHTML = '<p>Notices could not be loaded right now. Please contact the school on WhatsApp <a href="https://wa.me/923202223302" rel="noopener">0320-2223302</a>.</p>';
    });
})();
