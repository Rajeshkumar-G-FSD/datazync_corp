/* ═══════════════════════════════════════════════════════════════
   TEXT MOTION — vanilla JS versions of three text effects
   • split : main headings (h1)      — letters rise in one by one, hover lifts letters
   • blur  : subtitles                — words drop in from a blur
   • fold  : other headings & labels  — letters unfold like paper from a top hinge,
                                        hover re-folds letters near the pointer
   • reveal: cards & blocks           — fade + slide in
   Every animation replays each time the element scrolls into view,
   whether scrolling down or back up.

   Opt in/out per element:  data-motion="split|blur|fold|reveal"  or  data-no-motion
═══════════════════════════════════════════════════════════════ */
(function () {
  'use strict';

  if (!('IntersectionObserver' in window) || !Element.prototype.animate) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var SKIP = 'nav, #wa-panel, #wa-fab, .wa-fab-tip, .gsap-element, .polaroid, .ios-sheet, [data-no-motion]';

  var TEXT_GROUPS = [
    ['split', 'h1, [data-motion="split"]'],
    ['blur', '.hero-tagline, .hero-sub, .section-sub, .process-subtitle, .form-subtitle, .dream-desc, .cta-band p, h1 + p, [data-motion="blur"]'],
    ['fold', 'h2, .section-label, .process-label, .clients-label, .form-title, .feature-card h3, .perk-card h3, .step-card h3, ' +
             '.member-name, .cv-item-title, .role-title, .value-title, [data-motion="fold"]']
  ];
  var REVEAL = '.feature-card, .stat, .contact-info-item, .office-map-card, .contact-form-card, .vm-panel, .cv-item, ' +
               '.role-card, .perk-card, .benefit-item, .value-item, .step-card, .member-card, .cta-band, [data-motion="reveal"]';

  var EASE_OUT = 'cubic-bezier(.215,.61,.355,1)';   // ≈ power3.out
  var EASE_EXPO = 'cubic-bezier(.16,1,.3,1)';
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  var items = [];
  var byEl = new WeakMap();

  // ── Splitting ──────────────────────────────────────────────
  function isGradientText(el) {
    var cs = getComputedStyle(el);
    return (cs.webkitBackgroundClip === 'text' || cs.backgroundClip === 'text') && cs.backgroundImage !== 'none';
  }

  function makePiece(text, grad) {
    var s = document.createElement('span');
    s.className = 'tm-piece';
    if (grad) { s.classList.add('tm-grad-piece'); s.style.backgroundImage = grad; }
    s.textContent = text;
    return s;
  }

  function split(root, by) {
    var pieces = [];
    // Gradient-filled heading: every letter paints the gradient itself
    var rootGrad = isGradientText(root) ? getComputedStyle(root).backgroundImage : null;
    if (rootGrad) root.style.backgroundImage = 'none';
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          if (!n.nodeValue.trim()) return;
          var frag = document.createDocumentFragment();
          n.nodeValue.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
            var word = document.createElement('span');
            word.className = 'tm-word';
            word.setAttribute('aria-hidden', 'true');
            if (by === 'words') {
              var w = makePiece(part, rootGrad);
              word.appendChild(w); pieces.push(w);
            } else {
              Array.from(part).forEach(function (ch) {
                var c = makePiece(ch, rootGrad);
                word.appendChild(c); pieces.push(c);
              });
            }
            frag.appendChild(word);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== 'BR') {
          // A gradient-text span inside the heading moves as one piece so its gradient stays intact
          if (!rootGrad && isGradientText(n)) {
            n.classList.add('tm-piece');
            n.setAttribute('aria-hidden', 'true');
            pieces.push(n);
            return;
          }
          walk(n);
        }
      });
    })(root);
    return pieces;
  }

  function addScreenReaderText(root, text) {
    var sr = document.createElement('span');
    sr.textContent = text;
    sr.style.cssText = 'position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0';
    root.insertBefore(sr, root.firstChild);
  }

  // Elements with their own CSS entrance animation hand over to us
  function takeOver(el) {
    if (getComputedStyle(el).animationName !== 'none') {
      el.style.animation = 'none';
      el.style.opacity = '1';
      el.style.transform = 'none';
    }
  }

  function register(el, type) {
    if (byEl.has(el) || el.closest(SKIP)) return;
    if (el.parentElement && el.parentElement.closest('[data-tm-text]')) return;   // nested in another text effect
    var text = el.textContent.replace(/\s+/g, ' ').trim();
    if (!text) return;

    var item = { el: el, type: type, anims: [], pieces: null };
    if (type !== 'reveal') {
      // Long text reads better word-by-word
      if (type === 'fold' && text.length > 90) type = item.type = 'blur';
      if (type === 'split' && text.length > 160) type = item.type = 'blur';
      takeOver(el);
      el.setAttribute('data-tm-text', type);
      item.pieces = split(el, type === 'blur' ? 'words' : 'chars');
      if (!item.pieces.length) return;
      addScreenReaderText(el, text);
      el.classList.add('tm-' + type);
      if (finePointer && type === 'split') hoverLift(item);
      if (finePointer && type === 'fold') hoverRefold(item);
    } else {
      takeOver(el);
      el.classList.add('tm-reveal');
    }
    el.classList.add('tm-out');
    byEl.set(el, item);
    items.push(item);
    enterIO.observe(el);
    exitIO.observe(el);
  }

  // ── Animations ─────────────────────────────────────────────
  function stagger(n, each, maxTotal) { return Math.min(each, maxTotal / Math.max(1, n)); }

  var PLAY = {
    split: function (item) {
      var st = stagger(item.pieces.length, 50, 1300);
      return item.pieces.map(function (p, i) {
        return p.animate(
          [{ opacity: 0, transform: 'translateY(0.65em)' }, { opacity: 1, transform: 'translateY(0)' }],
          { duration: 1100, delay: i * st, easing: EASE_OUT, fill: 'backwards' });
      });
    },
    blur: function (item) {
      var st = stagger(item.pieces.length, 110, 1500);
      return item.pieces.map(function (p, i) {
        return p.animate([
          { opacity: 0, filter: 'blur(10px)', transform: 'translateY(-0.9em)' },
          { opacity: 0.5, filter: 'blur(5px)', transform: 'translateY(0.08em)', offset: 0.5 },
          { opacity: 1, filter: 'blur(0px)', transform: 'translateY(0)' }
        ], { duration: 750, delay: i * st, easing: 'ease-out', fill: 'backwards' });
      });
    },
    fold: function (item) {
      var st = stagger(item.pieces.length, 45, 900);
      return item.pieces.map(function (p, i) {
        return p.animate([
          { opacity: 0, transform: 'rotateX(-92deg)', filter: 'brightness(0.45)' },
          { opacity: 1, transform: 'rotateX(0deg)', filter: 'brightness(1)' }
        ], { duration: 650, delay: i * st, easing: EASE_OUT, fill: 'backwards' });
      });
    },
    reveal: function (item, dir, order) {
      return [item.el.animate([
        { opacity: 0, translate: '0 ' + (44 * dir) + 'px', scale: '0.97' },
        { opacity: 1, translate: '0 0', scale: '1' }
      ], { duration: 850, delay: order * 90, easing: EASE_EXPO, fill: 'backwards' })];
    }
  };

  function play(item, dir, order) {
    item.anims.forEach(function (a) { a.cancel(); });
    item.el.classList.remove('tm-out');
    item.anims = PLAY[item.type](item, dir, order);
    item.playing = true;
  }

  function reset(item) {
    item.anims.forEach(function (a) { a.cancel(); });
    item.anims = [];
    item.playing = false;
    item.el.classList.add('tm-out');
  }

  // Play when the element is well inside the viewport; reset only once it is fully off-screen,
  // so it replays on the next entry from either direction.
  var enterIO = new IntersectionObserver(function (entries) {
    var order = 0;
    entries.forEach(function (e) {
      var item = byEl.get(e.target);
      if (!item || !e.isIntersecting || item.playing) return;
      var fromTop = e.boundingClientRect.top < (e.rootBounds ? e.rootBounds.top : 0) + 1;
      play(item, fromTop ? -1 : 1, item.type === 'reveal' ? order++ : 0);
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' });

  var exitIO = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      var item = byEl.get(e.target);
      if (item && !e.isIntersecting) reset(item);
    });
  }, { threshold: 0 });

  // ── Hover effects ──────────────────────────────────────────
  function centersOf(pieces) {
    return pieces.map(function (p) {
      var r = p.getBoundingClientRect();
      return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
    });
  }

  function hoverLift(item) {
    var el = item.el, centers = null, raf = 0, pt = null;
    var em = parseFloat(getComputedStyle(el).fontSize) || 16;
    function frame() {
      raf = 0;
      if (!item.playing) return;
      item.pieces.forEach(function (p, i) {
        var y = 0;
        if (pt) {
          var dx = (centers[i].x - pt.x) / (em * 1.15), dy = (centers[i].y - pt.y) / (em * 1.6);
          y = -em * 0.2 * Math.exp(-(dx * dx + dy * dy) * 0.5);
        }
        p.style.translate = Math.abs(y) > 0.3 ? '0 ' + y.toFixed(1) + 'px' : '';
      });
    }
    el.addEventListener('pointerenter', function () { centers = centersOf(item.pieces); });
    el.addEventListener('pointermove', function (e) {
      if (!centers) centers = centersOf(item.pieces);
      pt = { x: e.clientX, y: e.clientY };
      if (!raf) raf = requestAnimationFrame(frame);
    });
    el.addEventListener('pointerleave', function () { pt = null; centers = null; if (!raf) raf = requestAnimationFrame(frame); });
  }

  function hoverRefold(item) {
    var el = item.el, centers = null, raf = 0, pt = null, RADIUS = 140, ANGLE = 45;
    function frame() {
      raf = 0;
      if (!item.playing) return;
      item.pieces.forEach(function (p, i) {
        var a = 0;
        if (pt) {
          var d = Math.hypot(centers[i].x - pt.x, centers[i].y - pt.y) / RADIUS;
          if (d < 1) a = ANGLE * (1 - d * d * (3 - 2 * d));
        }
        p.style.rotate = a > 0.5 ? 'x ' + (-a).toFixed(1) + 'deg' : '';
      });
    }
    el.addEventListener('pointerenter', function () { centers = centersOf(item.pieces); });
    el.addEventListener('pointermove', function (e) {
      if (!centers) centers = centersOf(item.pieces);
      pt = { x: e.clientX, y: e.clientY };
      if (!raf) raf = requestAnimationFrame(frame);
    });
    el.addEventListener('pointerleave', function () { pt = null; centers = null; if (!raf) raf = requestAnimationFrame(frame); });
  }

  // ── Boot ───────────────────────────────────────────────────
  function scan(scope) {
    scope = scope || document;
    TEXT_GROUPS.forEach(function (g) {
      scope.querySelectorAll(g[1]).forEach(function (el) { register(el, g[0]); });
    });
    scope.querySelectorAll(REVEAL).forEach(function (el) { register(el, 'reveal'); });
  }

  function boot() { scan(); }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();

  window.TextMotion = { refresh: scan };
})();
