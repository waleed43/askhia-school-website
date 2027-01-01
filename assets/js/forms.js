// Enquiry and contact forms: validate, then open WhatsApp with the details prefilled (or email as a fallback).
(function () {
  var WA_NUMBER = '923202223302';
  var EMAIL = 'askhiamps@yahoo.com';

  function digits(v) { return (v.match(/\d/g) || []).length; }

  function rules(form) {
    if (form.hasAttribute('data-enquiry')) {
      return [
        ['parent', function (v) { return v.trim().length >= 2 ? '' : 'Please enter the parent name.'; }],
        ['phone', function (v) { return digits(v) >= 10 && digits(v) <= 15 && /^[+\d\s()-]+$/.test(v.trim()) ? '' : 'Please enter a valid phone number, for example 0300-1234567.'; }],
        ['child', function (v) { return v.trim().length >= 2 ? '' : 'Please enter the child name.'; }],
        ['class', function (v) { return v ? '' : 'Please select a class.'; }],
        ['campus', function (v) { return v ? '' : 'Please select a campus.'; }]
      ];
    }
    return [
      ['name', function (v) { return v.trim().length >= 2 ? '' : 'Please enter your name.'; }],
      ['phone', function (v) { return digits(v) >= 10 && digits(v) <= 15 && /^[+\d\s()-]+$/.test(v.trim()) ? '' : 'Please enter a valid phone number, for example 0300-1234567.'; }],
      ['message', function (v) { return v.trim().length >= 5 ? '' : 'Please write your message.'; }]
    ];
  }

  function validate(form) {
    var ok = true, firstBad = null;
    rules(form).forEach(function (r) {
      var el = form.elements[r[0]];
      var err = document.getElementById(el.id + '-err');
      var msg = r[1](el.value || '');
      if (msg) {
        ok = false;
        el.setAttribute('aria-invalid', 'true');
        if (err) { err.textContent = msg; err.hidden = false; el.setAttribute('aria-describedby', err.id); }
        if (!firstBad) firstBad = el;
      } else {
        el.removeAttribute('aria-invalid');
        el.removeAttribute('aria-describedby');
        if (err) { err.textContent = ''; err.hidden = true; }
      }
    });
    if (firstBad) firstBad.focus();
    return ok;
  }

  function val(form, n) { return form.elements[n] ? form.elements[n].value.trim() : ''; }

  function buildMessage(form) {
    var lines;
    if (form.hasAttribute('data-enquiry')) {
      lines = ['Admission enquiry from the ASKHIA website',
        'Parent name: ' + val(form, 'parent'),
        'Phone: ' + val(form, 'phone'),
        'Child name: ' + val(form, 'child'),
        'Class: ' + val(form, 'class'),
        'Campus: ' + val(form, 'campus')];
      if (val(form, 'message')) lines.push('Message: ' + val(form, 'message'));
    } else {
      lines = ['Message from the ASKHIA website contact form',
        'Name: ' + val(form, 'name'),
        'Phone: ' + val(form, 'phone')];
      if (val(form, 'campus')) lines.push('Campus: ' + val(form, 'campus'));
      lines.push('Message: ' + val(form, 'message'));
    }
    return lines.join('\n');
  }

  function subject(form) {
    return form.hasAttribute('data-enquiry') ? 'Admission enquiry - ' + val(form, 'child') + ' (' + val(form, 'class') + ')' : 'Website contact message from ' + val(form, 'name');
  }

  window.ASKHIA_FORMS = {
    buildMessage: buildMessage,
    whatsappUrl: function (form) { return 'https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(buildMessage(form)); },
    emailUrl: function (form) { return 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subject(form)) + '&body=' + encodeURIComponent(buildMessage(form)); },
    validate: validate
  };

  document.querySelectorAll('form[data-enquiry], form[data-contact]').forEach(function (form) {
    var status = form.querySelector('.form-status');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!validate(form)) { status.textContent = 'Please correct the highlighted fields.'; return; }
      var url = window.ASKHIA_FORMS.whatsappUrl(form);
      status.textContent = 'Opening WhatsApp with your details filled in. If it does not open, use “Send by email instead”.';
      var w = window.open(url, '_blank', 'noopener');
      if (!w) window.location.href = url;
    });
    var emailBtn = form.querySelector('[data-email]');
    if (emailBtn) emailBtn.addEventListener('click', function () {
      if (!validate(form)) { status.textContent = 'Please correct the highlighted fields.'; return; }
      status.textContent = 'Opening your email app with the details filled in.';
      window.location.href = window.ASKHIA_FORMS.emailUrl(form);
    });
    form.addEventListener('input', function (e) {
      var el = e.target;
      if (el.getAttribute('aria-invalid') === 'true') {
        el.removeAttribute('aria-invalid');
        var err = document.getElementById(el.id + '-err');
        if (err) err.hidden = true;
      }
    });
  });
})();
