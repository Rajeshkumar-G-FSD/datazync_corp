/* ═══════════════════════════════════════════════════════════════
   DataZync — InputGuard
   Blocks invalid characters while typing/pasting and reports why.

   InputGuard.attach(el, kind, onBlocked, opts)
     kind: 'name' | 'phone' | 'email' | 'company' | 'url' | 'text' | 'year'
     onBlocked(message): called when something was removed/blocked
     opts.max: number or function() → max length (digits for phone)
   InputGuard.clean(kind, value, opts) → { value, reason }
═══════════════════════════════════════════════════════════════ */
(function () {
  var KINDS = {
    name: {
      strip: /[^\p{L}\p{M} .'-]/gu, max: 50,
      bad: 'Name can contain letters only — numbers and symbols are not allowed.'
    },
    phone: {
      strip: /\D/g, max: 10,
      bad: 'Phone number can contain digits only.'
    },
    year: {
      strip: /\D/g, max: 4,
      bad: 'Year can contain digits only.'
    },
    email: {
      strip: /[^A-Za-z0-9._%+\-@]/g, max: 80,
      bad: 'Email can contain only letters, numbers and . _ - + @ (no spaces).'
    },
    company: {
      strip: /[^\p{L}\p{M}\p{N} &.,'()\/-]/gu, max: 80,
      bad: 'Only letters, numbers and & . , - ( ) / are allowed here.'
    },
    url: {
      strip: /\s/g, max: 200,
      bad: 'Links cannot contain spaces.'
    },
    text: { strip: null, max: 1000, bad: '' }
  };

  function maxOf(k, opts) {
    var m = opts && opts.max != null ? opts.max : k.max;
    return typeof m === 'function' ? m() : m;
  }

  function clean(kind, v, opts) {
    var k = KINDS[kind] || KINDS.text, reason = null, out = v;
    if (kind === 'phone') {
      // Accept pasted "+91 98765 43210" / "098765 43210" for 10-digit numbers
      var d = out.replace(/\D/g, ''), max = maxOf(k, opts);
      if (max === 10 && d.length === 12 && d.indexOf('91') === 0) d = d.slice(2);
      else if (d.length === max + 1 && d.charAt(0) === '0') d = d.slice(1);
      if (/[^\d\s]/.test(out.replace(/^\s*\+/, ''))) reason = k.bad;
      out = d;
    } else if (k.strip) {
      var stripped = out.replace(k.strip, '');
      if (stripped !== out) reason = k.bad;
      out = stripped;
    }
    if (kind === 'name' || kind === 'company') out = out.replace(/^\s+/, '').replace(/\s{2,}/g, ' ');
    if (kind === 'email') out = out.replace(/@{2,}/g, '@');
    var mx = maxOf(k, opts);
    if (mx && out.length > mx) {
      out = out.slice(0, mx);
      reason = kind === 'phone' ? 'Maximum ' + mx + ' digits allowed for the mobile number.'
             : 'Maximum ' + mx + ' characters allowed.';
    }
    return { value: out, reason: reason };
  }

  function attach(el, kind, onBlocked, opts) {
    if (!el || el._guarded) return;
    el._guarded = true;
    var k = KINDS[kind] || KINDS.text;
    if (kind === 'phone' || kind === 'year') el.setAttribute('inputmode', 'numeric');
    if (kind === 'email') { el.setAttribute('autocapitalize', 'off'); el.setAttribute('spellcheck', 'false'); }
    var mx = maxOf(k, opts);
    if (mx && kind !== 'phone') el.setAttribute('maxlength', String(mx));

    el.addEventListener('input', function () {
      var v = el.value, r = clean(kind, v, opts);
      if (r.value !== v) {
        var pos = el.selectionStart != null ? el.selectionStart - (v.length - r.value.length) : r.value.length;
        el.value = r.value;
        try { el.setSelectionRange(Math.max(0, pos), Math.max(0, pos)); } catch (e) {}
      }
      if (r.reason && onBlocked) onBlocked(r.reason);
    });
  }

  window.InputGuard = { attach: attach, clean: clean };
})();
