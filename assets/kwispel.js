/* Kwispel, alive: the mascot looks at your mouse, wags, can be petted and walks along down the page. No libraries. */
(function () {
  'use strict';
  var hero = document.querySelector('.hero'), phones = document.querySelector('.hero .phones'), main = document.getElementById('main');
  if (!hero || !phones || !main || !document.documentElement.animate) return;
  var still = matchMedia('(prefers-reduced-motion:reduce)').matches, NL = document.documentElement.lang.slice(0, 2) === 'nl';
  var NS = 'http://www.w3.org/2000/svg', TAU = Math.PI * 2, now = 0, uid = 0;
  var PAW = '<ellipse cx="12" cy="16.4" rx="5.6" ry="4.7"/><ellipse cx="4.6" cy="10.6" rx="2.3" ry="3.1" transform="rotate(-24 4.6 10.6)"/><ellipse cx="9.2" cy="6.3" rx="2.4" ry="3.4" transform="rotate(-7 9.2 6.3)"/><ellipse cx="14.8" cy="6.3" rx="2.4" ry="3.4" transform="rotate(7 14.8 6.3)"/><ellipse cx="19.4" cy="10.6" rx="2.3" ry="3.1" transform="rotate(24 19.4 10.6)"/>';
  var HEART = '<path d="M12 21C5 15.500 2 12 2 8a5.300 5.300 0 0 1 10-2.500A5.300 5.300 0 0 1 22 8c0 4-3 7.500-10 13z"/>';
  var SOFT = ['#8CC3DC', '#FFCB66', '#8FD0AC', '#F4A6AC', '#B7ABEE'];
  function cl(v, a, b) { return v < a ? a : v > b ? b : v; }
  function rnd(a, b) { return a + Math.random() * (b - a); }

  // where is the mouse or finger?
  var m = { x: 0, y: 0, t: -99, v: 0 };
  function see(e) { m.v += Math.hypot(e.clientX - m.x, e.clientY - m.y); m.x = e.clientX; m.y = e.clientY; m.t = performance.now() / 1000; wake(); }
  addEventListener('pointermove', see, { passive: true }); addEventListener('pointerdown', see, { passive: true });
  document.addEventListener('pointerleave', function () { m.t = -99; });

  function drawing(k) {
    var ear = 'M198 68C222 46 252 58 266 92C278 122 292 150 280 174C268 194 238 190 232 160C227 130 222 98 198 68Z';
    return '<defs>' +
      '<radialGradient id="h' + k + '" cx=".42" cy=".3" r=".8"><stop offset="0" stop-color="#FFE7AC"/><stop offset=".55" stop-color="#FFD583"/><stop offset="1" stop-color="#F3B65A"/></radialGradient>' +
      '<linearGradient id="e' + k + '" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="#F8B04C"/><stop offset="1" stop-color="#D9822B"/></linearGradient>' +
      '<linearGradient id="b' + k + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EFAE50"/><stop offset=".3" stop-color="#FFD27C"/><stop offset="1" stop-color="#F6BC62"/></linearGradient>' +
      '<linearGradient id="l' + k + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD583" stop-opacity="0"/><stop offset=".3" stop-color="#FFD88C"/><stop offset="1" stop-color="#FFE3A8"/></linearGradient>' +
      '<radialGradient id="s' + k + '"><stop offset="0" stop-color="#1C2B36" stop-opacity=".28"/><stop offset="1" stop-color="#1C2B36" stop-opacity="0"/></radialGradient>' +
      '<clipPath id="c' + k + '"><path data-p="clip"/></clipPath></defs>' +
      '<ellipse data-p="shadow" cx="150" cy="389" rx="122" ry="15" fill="url(#s' + k + ')"/>' +
      '<g data-p="all">' +
      '<g data-p="tail"><path d="M108 354C62 354 22 322 14 272C11 248 41 240 48 264C56 294 82 314 118 318Z" fill="url(#e' + k + ')"/><path d="M17.500 286C16 281 15 277 14 272C11 248 41 240 48 264C49 268 50 271 52 275C42 271 38 281 31 278C26 277 23 286 17.500 286Z" fill="#FFF1D0"/></g>' +
      '<g data-p="body"><path d="M112 190C92 228 72 280 75 332C78 374 110 384 150 384C190 384 222 374 225 332C228 280 208 228 188 190Z" fill="url(#b' + k + ')"/>' +
      '<ellipse cx="150" cy="292" rx="40" ry="62" fill="#FFF1D0" opacity=".9"/>' +
      '<path d="M78 312C92 296 116 306 118 340C119 366 108 382 92 382C72 380 68 336 78 312Z" fill="#F5BC63"/><path d="M222 312C208 296 184 306 182 340C181 366 192 382 208 382C228 380 232 336 222 312Z" fill="#F5BC63"/>' +
      '<g fill="#FFDD98"><ellipse cx="82" cy="378" rx="30" ry="14"/><ellipse cx="218" cy="378" rx="30" ry="14"/></g>' +
      '<g stroke="#D99A45" stroke-width="3" stroke-linecap="round" fill="none"><path d="M70 376v8M82 377v9M230 376v8M218 377v9"/></g>' +
      '<g><path d="M106 268C104 310 106 350 104 374C104 392 146 392 146 374C146 340 148 300 146 268Z" fill="url(#l' + k + ')"/><path d="M118 377v9M131 377v9" stroke="#D99A45" stroke-width="3" stroke-linecap="round"/></g>' +
      '<g data-p="paw"><path d="M154 268C152 300 154 340 154 374C154 392 196 392 196 374C194 350 196 310 194 268Z" fill="url(#l' + k + ')"/><path d="M169 377v9M182 377v9" stroke="#D99A45" stroke-width="3" stroke-linecap="round"/></g>' +
      '<path d="M104 204Q150 236 196 204L200 220Q150 254 100 220Z" fill="#2B7A9E"/><path d="M104 204Q150 236 196 204" fill="none" stroke="#5FA9C9" stroke-width="3"/>' +
      '<g data-p="tag"><circle cx="150" cy="254" r="17" fill="#FFB627" stroke="#fff" stroke-width="3.500"/><g transform="translate(139.200 243) scale(.9)" fill="#fff">' + PAW + '</g></g></g>' +
      '<g data-p="head"><g data-p="hat" class="hide"><path d="M150 -34L118 50Q150 62 182 50Z" fill="#FFB627"/><path d="M138 -2L161 -5M128 24Q150 32 172 22" stroke="#F08A7E" stroke-width="8" fill="none"/><circle cx="150" cy="-34" r="11" fill="#F08A7E"/></g>' +
      '<g data-p="tuft"><path d="M108 66C114 38 146 18 172 20C184 22 180 32 170 36C188 32 202 40 194 48C186 54 176 50 170 62Z" fill="#FFE09A"/></g>' +
      '<path d="M150 42C206 42 240 80 243 128C246 180 206 208 150 208C94 208 54 180 57 128C60 80 94 42 150 42Z" fill="url(#h' + k + ')"/>' +
      '<g data-p="cheeks" fill="#F58A96" opacity=".62"><ellipse cx="86" cy="156" rx="17" ry="13"/><ellipse cx="214" cy="156" rx="17" ry="13"/></g>' +
      '<g data-p="muzzle"><ellipse cx="150" cy="164" rx="42" ry="30" fill="#FFF1D0" opacity=".85"/>' +
      '<g data-p="open"><path data-p="mouth" fill="#6E2420"/><ellipse data-p="tongue" cx="150" fill="#F47F8E" clip-path="url(#c' + k + ')"/></g>' +
      '<path d="M124 161Q137 174 150 160Q163 174 176 161" fill="none" stroke="#4A2A1C" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>' +
      '<g data-p="nose"><path d="M150 131C162 131 168 136 167 142C165 150 156 155 150 155C144 155 135 150 133 142C132 136 138 131 150 131Z" fill="#38231A"/><ellipse cx="145" cy="137" rx="6" ry="2.800" fill="#fff" opacity=".5"/></g>' +
      '<g data-p="brows" stroke="#D08A33" stroke-width="5.500" stroke-linecap="round" fill="none"><path d="M100 98Q110 91 121 96"/><path d="M200 98Q190 91 179 96"/></g>' +
      '<g data-p="eyes"><g data-p="look"><g data-p="e0"><ellipse cx="110" cy="122" rx="12" ry="14.500" fill="#38231A"/><circle cx="106" cy="116" r="4.800" fill="#fff"/><circle cx="115" cy="128" r="2.200" fill="#fff" opacity=".8"/></g><g data-p="e1"><ellipse cx="190" cy="122" rx="12" ry="14.500" fill="#38231A"/><circle cx="186" cy="116" r="4.800" fill="#fff"/><circle cx="195" cy="128" r="2.200" fill="#fff" opacity=".8"/></g></g>' +
      '<path data-p="glad" class="hide" d="M93 128Q110 102 127 128M173 128Q190 102 207 128" fill="none" stroke="#38231A" stroke-width="8" stroke-linecap="round"/>' +
      '<path data-p="nap" class="hide" d="M96 122Q110 133 124 122M176 122Q190 133 204 122" fill="none" stroke="#38231A" stroke-width="6.500" stroke-linecap="round"/></g>' +
      '<g data-p="earL"><g transform="translate(300 0) scale(-1 1)"><path d="' + ear + '" fill="url(#e' + k + ')"/><path d="M212 72C236 66 250 84 258 108" fill="none" stroke="#FFD08A" stroke-width="5" stroke-linecap="round" opacity=".6"/></g></g>' +
      '<g data-p="earR"><path d="' + ear + '" fill="url(#e' + k + ')"/><path d="M212 72C236 66 250 84 258 108" fill="none" stroke="#FFD08A" stroke-width="5" stroke-linecap="round" opacity=".6"/></g>' +
      '</g></g>';
  }

  // a value on a spring
  function S(k, d) { this.k = k; this.d = d; this.p = 0; this.v = 0; }
  S.prototype.go = function (to, dt) { this.v += ((to - this.p) * this.k - this.v * this.d) * dt; this.p += this.v * dt; return this.p; };

  var dogs = [];
  function Dog(parent, cls, before) {
    var self = this, k = 'kwl' + (++uid), el = document.createElement('div'); el.className = 'kwl ' + (cls || ''); el.setAttribute('aria-hidden', 'true');
    el.innerHTML = '<svg viewBox="0 0 300 400" xmlns="' + NS + '">' + drawing(k) + '</svg><span class="kwl-say">' + (NL ? 'Waf!' : 'Woof!') + '</span>';
    parent.insertBefore(el, before || null); this.el = el; this.p = {}; el.querySelectorAll('[data-p]').forEach(function (e) { self.p[e.getAttribute('data-p')] = e; });
    this.say = el.querySelector('.kwl-say'); this.x = new S(70, 11); this.y = new S(70, 11); this.r = new S(60, 9); this.eL = new S(90, 7); this.eR = new S(80, 6.500); this.h = new S(170, 11); this.sq = new S(260, 12); this.open = new S(130, 17); this.tg = new S(60, 4); this.lift = new S(90, 11);
    this.wag = rnd(0, 6); this.joy = 0; this.pet = 0; this.glad = 0; this.blink = 2; this.look = [0, 0]; this.next = 0; this.vy = 0; this.air = 0; this.wave = 0; this.nap = false; this.z = 0; this.bits = []; this.seen = false; this.face = ''; this.idle = 0;
    new IntersectionObserver(function (e) { self.seen = e[e.length - 1].isIntersecting; if (self.seen) wake(); }).observe(el);
    el.addEventListener('click', function () { self.bark(); });
    el.addEventListener('pointermove', function (e) { if (e.pointerType === 'mouse') self.pet = Math.min(1.600, self.pet + .035); }, { passive: true });
    this.draw(0); dogs.push(this);
  }
  Dog.prototype.bark = function () {
    var s = this; this.nap = false; this.idle = 0; if (still) return; this.jump(); this.glad = 1.700; this.say.classList.add('on'); clearTimeout(this.sayT); this.sayT = setTimeout(function () { s.say.classList.remove('on'); }, 1200);
    for (var i = 0; i < 7; i++) this.bit('heart'); wake();
  };
  Dog.prototype.jump = function () { if (this.air <= 0) { this.vy = 620; this.air = .01; this.sq.v -= 2.500; } };
  Dog.prototype.party = function () {
    this.p.hat.classList.remove('hide'); this.nap = false; this.glad = 4; if (still) return; this.jump(); this.wave = 2.600; for (var i = 0; i < 46; i++) this.bit('conf'); wake();
  };
  Dog.prototype.bit = function (kind) {
    if (this.bits.length > 90) return;
    var e = document.createElement('i'), W = this.el.offsetWidth, a = rnd(-2.700, -.45), v = kind === 'heart' ? rnd(70, 150) : rnd(170, 460), size = kind === 'heart' ? rnd(13, 25) : rnd(6, 11); e.className = 'kwl-bit'; e.style.width = size + 'px'; e.style.height = size * (kind === 'heart' ? 1 : .7) + 'px';
    if (kind === 'heart') e.innerHTML = '<svg viewBox="0 0 24 24" fill="' + (Math.random() < .5 ? '#F0697A' : '#F79AA5') + '">' + HEART + '</svg>'; else { e.style.background = ['#FFB627', '#F08A7E', '#6CC59B', '#A796EE', '#fff', '#8FD3F0'][Math.floor(rnd(0, 6))]; e.style.borderRadius = Math.random() < .4 ? '50%' : '2px'; }
    this.el.appendChild(e); this.bits.push({ e: e, k: kind, x: W * rnd(.3, .7), y: W * rnd(.1, .45), vx: Math.cos(a) * v, vy: Math.sin(a) * v, t: 0, l: rnd(1.100, 2), r: rnd(0, 360), w: rnd(-300, 300), o: rnd(0, 6) });
  };
  Dog.prototype.set = function (f) { if (this.face === f) return; this.face = f; this.p.look.classList.toggle('hide', f !== ''); this.p.glad.classList.toggle('hide', f !== 'glad'); this.p.nap.classList.toggle('hide', f !== 'nap'); };
  Dog.prototype.step = function (dt) {
    var b = this.el.getBoundingClientRect(), s = b.width / 300, cx = b.left + b.width / 2, cy = b.top + 125 * s, live = now - m.t < 4, dx = m.x - cx, dy = m.y - cy, near = live ? cl(1 - (Math.hypot(dx, dy) - b.width * .5) / 340, 0, 1) : 0, tx, ty, roll = 0;
    this.idle = live ? 0 : this.idle + dt;
    if (live) { if (this.nap) { this.nap = false; this.jump(); } tx = cl(dx / (innerWidth * .3), -1, 1); ty = cl(dy / (innerHeight * .42), -1, 1); roll = tx * 5 + (near > .55 && !this.pet ? Math.sin(now * .9) * 9 : 0); }
    else { if ((this.next -= dt) < 0) { this.next = rnd(1.200, 3.400); this.look = [rnd(-.9, .9), rnd(-.35, .5)]; this.tilt = rnd(-9, 9); if (Math.random() < .14) this.wave = 1.700; } tx = this.look[0]; ty = this.look[1]; roll = this.tilt || 0; if (this.idle > 24 && this.glad <= 0) this.nap = true; }
    if (this.nap) { tx = .12; ty = .85 + Math.sin(now * 1.500) * .08; roll = 6; }
    this.pet = Math.max(0, this.pet - dt * .55); this.glad = Math.max(0, this.glad - dt); this.wave = Math.max(0, this.wave - dt);
    var glad = this.glad > 0 || this.pet > .5; if (this.pet > .5) { roll += Math.sin(now * 5) * 7; if (Math.random() < dt * 3.500) this.bit('heart'); }
    this.joy += ((glad ? 1 : near * .75 + .22) - this.joy) * Math.min(1, dt * 4); if (this.nap) this.joy = Math.min(this.joy, .02);
    var px = this.x.p; this.x.go(tx, dt); this.y.go(ty, dt); this.r.go(roll, dt); var vx = (this.x.p - px) / Math.max(dt, .001);
    if (this.air > 0) { this.air += this.vy * dt; this.vy -= 2300 * dt; if (this.air <= 0) { this.air = 0; this.sq.v += 3.200; if (glad && this.glad > 1) { this.vy = 380; this.air = .01; } } }
    this.sq.go(0, dt); this.eL.go(vx * 5 - this.vy * (this.air > 0 ? .055 : 0) - this.joy * 5, dt); this.eR.go(vx * 5 + this.vy * (this.air > 0 ? .055 : 0) + this.joy * 5, dt);
    this.tg.go(-vx * 6, dt); this.open.go(this.nap ? 0 : cl(this.joy * 1.500 - .35, 0, 1) * (.88 + Math.sin(now * 9) * .12), dt); this.lift.go(this.wave > 0 ? 1 : 0, dt); this.wag += dt * (5 + this.joy * 17);
    if ((this.blink -= dt) < -.13) this.blink = rnd(1.600, 5); this.set(this.nap ? 'nap' : glad ? 'glad' : '');
    if (this.nap && (this.z -= dt) < 0) { this.z = 1.100; var z = document.createElement('span'); z.className = 'kwl-z'; z.textContent = 'z'; z.style.cssText = 'left:72%;top:6%;font-size:' + rnd(16, 28).toFixed(0) + 'px'; z.addEventListener('animationend', function () { z.remove(); }); this.el.appendChild(z); }
    this.bits = this.bits.filter(function (p) {
      p.t += dt; if (p.t > p.l) { p.e.remove(); return false; } p.vy += (p.k === 'heart' ? -20 : 620) * dt; if (p.k !== 'heart') p.vx *= 1 - dt; else p.vx *= 1 - dt * 1.500; p.x += p.vx * dt; p.y += p.vy * dt; p.r += p.w * dt;
      p.e.style.transform = 'translate(' + (p.x + (p.k === 'heart' ? Math.sin(p.t * 4 + p.o) * 7 : 0)).toFixed(1) + 'px,' + p.y.toFixed(1) + 'px) rotate(' + (p.k === 'heart' ? Math.sin(p.t * 3 + p.o) * 14 : p.r).toFixed(0) + 'deg) scale(' + Math.min(1, p.t * 7).toFixed(2) + ')'; p.e.style.opacity = cl((p.l - p.t) * 2.500, 0, 1); return true;
    });
    this.draw(now);
  };
  Dog.prototype.draw = function (t) {
    var p = this.p, x = this.x.p, y = this.y.p, breath = Math.sin(t * (this.nap ? 1.500 : 2.600)) * .009, q = cl(this.sq.p, -.12, .12), o = Math.max(0, this.open.p);
    function T(e, s) { e.setAttribute('transform', s); }
    function mv(e, d, extra) { T(e, 'translate(' + (x * d * 22).toFixed(2) + ' ' + (y * d * 15).toFixed(2) + ')' + (extra || '')); }
    T(p.all, 'translate(0 ' + (-this.air * .42).toFixed(2) + ') translate(150 386) scale(' + (1 + q).toFixed(4) + ' ' + (1 - q).toFixed(4) + ') translate(-150 -386)');
    var sh = 1 / (1 + this.air * .006); T(p.shadow, 'translate(150 389) scale(' + sh.toFixed(3) + ') translate(-150 -389)');
    T(p.body, 'translate(150 384) scale(' + (1 - breath * .5).toFixed(4) + ' ' + (1 + breath).toFixed(4) + ') translate(-150 -384)');
    T(p.tail, 'rotate(' + (Math.sin(this.wag) * (5 + this.joy * 21) - 4).toFixed(2) + ' 108 340)');
    T(p.tag, 'rotate(' + this.tg.p.toFixed(2) + ' 150 226)');
    var l = this.lift.p; T(p.paw, 'rotate(' + (-l * 128 + (l > .4 ? Math.sin(t * 11) * 13 * l : 0)).toFixed(2) + ' 176 284)');
    T(p.head, 'translate(' + (x * 13).toFixed(2) + ' ' + (y * 9 - breath * 260 + (this.nap ? 16 : 0)).toFixed(2) + ') rotate(' + this.r.p.toFixed(2) + ' 150 200)');
    mv(p.tuft, -.25); mv(p.hat, -.2); mv(p.cheeks, .55); mv(p.muzzle, .85); mv(p.nose, 1.150); mv(p.brows, .6, ' translate(0 ' + (-Math.max(0, -y) * 5).toFixed(2) + ')'); mv(p.eyes, .7);
    mv(p.earL, -.32, ' rotate(' + this.eL.p.toFixed(2) + ' 96 76)'); mv(p.earR, -.32, ' rotate(' + this.eR.p.toFixed(2) + ' 204 76)');
    T(p.look, 'translate(' + (x * 3.500).toFixed(2) + ' ' + (y * 3).toFixed(2) + ')'); var b = this.blink < 0 ? .1 : 1; T(p.e0, 'translate(110 122) scale(' + (1 - Math.max(0, -x) * .14).toFixed(3) + ' ' + b + ') translate(-110 -122)'); T(p.e1, 'translate(190 122) scale(' + (1 - Math.max(0, x) * .14).toFixed(3) + ' ' + b + ') translate(-190 -122)');
    p.open.classList.toggle('hide', o < .06); var d = 'M127 163Q138 172 150 162Q162 172 173 163C174 ' + (168 + 44 * o).toFixed(1) + ' 126 ' + (168 + 44 * o).toFixed(1) + ' 127 163Z'; p.mouth.setAttribute('d', d); p.clip.setAttribute('d', d); p.tongue.setAttribute('cy', (160 + 31 * o).toFixed(1)); p.tongue.setAttribute('rx', 15); p.tongue.setAttribute('ry', (13 * o).toFixed(1));
  };

  // paw prints where the mouse walks
  var walk = null, wx = 0, wy = 0, side = 1, hue = 0;
  function pad(e) {
    if (e.pointerType !== 'mouse') return; var b = hero.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top, dx = x - wx, dy = y - wy, d = Math.hypot(dx, dy);
    if (d > 260) { wx = x; wy = y; return; } if (d < 44 || walk.childNodes.length > 44) return;
    side = -side; if (Math.random() < .09) hue++; var s = document.createElementNS(NS, 'svg'); s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('fill', SOFT[hue % 5]); s.innerHTML = PAW;
    s.style.cssText = 'left:' + (x - dy / d * 11 * side).toFixed(1) + 'px;top:' + (y + dx / d * 11 * side).toFixed(1) + 'px;rotate:' + (Math.atan2(dy, dx) * 180 / Math.PI + 90).toFixed(0) + 'deg';
    s.addEventListener('animationend', function () { s.remove(); }); walk.appendChild(s); wx = x; wy = y;
  }

  // the walk down the page
  var trail = null, at = 0, arrived = false;
  function plan() {
    if (trail) trail.el.remove(); var W = document.documentElement.clientWidth, off = scrollY + main.getBoundingClientRect().top, small = W < 901, size = small ? 15 : 25, gap = small ? 30 : 46, wide = small ? 5 : 11;
    var edge = small ? 11 : Math.max(13, (W - 1080) / 4), cta = document.querySelector('.cta'), end = cta.closest('section'), x = W - edge, list = [], D = innerHeight * .2;
    function top(e) { return e.getBoundingClientRect().top + scrollY - off; }
    var first = document.querySelector('.trust') || hero, y0 = first.getBoundingClientRect().bottom + scrollY - off + 22, y = y0, pts = [[small ? W * .3 : W * .55, y0, y0]], s = first.nextElementSibling;
    pts.push([x, y0, y0 + D]);
    for (; s && s !== end; s = s.nextElementSibling) if (s.tagName === 'SECTION' && s.offsetHeight > 380 && s.nextElementSibling !== end) { y = top(s) + s.offsetHeight - (small ? 14 : 22); var ky = pts[pts.length - 1][2]; pts.push([x, y, Math.max(ky + 10, y - D / 2)]); x = x > W / 2 ? edge : W - edge; pts.push([x, y, y + D / 2]); }
    y = top(cta) - 26; pts.push([x, y, Math.max(pts[pts.length - 1][2] + 10, y - D / 2)], [W / 2, y, y + D / 2]);
    var svg = document.createElementNS(NS, 'svg'), html = '<defs><g id="kwlpaw" transform="scale(' + size / 24 + ') translate(-12 -12)">' + PAW + '</g></defs>'; svg.setAttribute('class', 'kwl-trail'); svg.setAttribute('width', W); svg.setAttribute('height', 10); svg.setAttribute('aria-hidden', 'true');
    for (var i = 1, sd = 1, n = 0; i < pts.length; i++) {
      var a = pts[i - 1], b = pts[i], L = Math.abs(b[0] - a[0]) + Math.abs(b[1] - a[1]), c = Math.max(1, Math.round(L / gap)), ux = Math.sign(b[0] - a[0]), uy = Math.sign(b[1] - a[1]), j;
      for (j = 0; j < c; j++) { var q = (j + .5) / c; sd = -sd; var px = a[0] + (b[0] - a[0]) * q - uy * sd * wide * .5, py = a[1] + (b[1] - a[1]) * q + ux * sd * wide * .5; list.push(a[2] + (b[2] - a[2]) * q); html += '<g fill="' + SOFT[Math.floor(n++ / 14) % 5] + '" transform="translate(' + px.toFixed(1) + ' ' + py.toFixed(1) + ') rotate(' + (Math.atan2(uy, ux) * 180 / Math.PI + 90 + sd * 7).toFixed(0) + ')"><use href="#kwlpaw"/></g>'; }
    }
    svg.innerHTML = html; main.appendChild(svg); trail = { el: svg, g: svg.querySelectorAll(':scope > g'), key: list, off: off, h: document.documentElement.scrollHeight }; at = 0; follow(true);
  }
  function follow(all) {   // returns true while paws are still being put down
    if (!trail) return false; var to = scrollY - trail.off + innerHeight * .64, n = 0; if (scrollY < 8) to = 0; while (n < trail.key.length && trail.key[n] <= to) n++;
    if (at === n) return false; var step = all ? 1e4 : Math.max(1, Math.ceil(Math.abs(n - at) / 7)); while (at !== n && step--) { if (at < n) trail.g[at++].classList.add('on'); else trail.g[--at].classList.remove('on'); }
    if (at === trail.key.length && !arrived && endDog) { arrived = true; endDog.party(); } return at !== n;
  }

  var going = false, last = 0, beat = 0;
  function wake() { if (!going && !still) { going = true; last = performance.now(); requestAnimationFrame(tick); } }
  function tick(t) {
    var dt = cl((t - last) / 1000, 0, .034), more = false; last = t; now = t / 1000; if (document.hidden) { going = false; return; }
    dogs.forEach(function (d) { if (d.seen) { d.step(dt); more = true; } }); if ((beat += dt) > .035) { beat = 0; follow(); } if (trail && at < trail.key.length) more = more || follow();
    if (more) requestAnimationFrame(tick); else going = false;
  }

  phones.classList.add('kw-on'); new Dog(phones); var wrap = hero.querySelector('.wrap'); new Dog(wrap, 'kwl-top');
  var img = document.querySelector('.cta-kw'), endDog = null; if (img) { endDog = new Dog(img.parentNode, '', img); img.remove(); if (still) endDog.party(); }
  if (still) return;
  setTimeout(function () { dogs.forEach(function (d) { d.wave = 2; }); wake(); }, 900);
  walk = document.createElement('div'); walk.className = 'kwl-walk'; hero.insertBefore(walk, hero.firstChild); hero.addEventListener('pointermove', pad, { passive: true });
  addEventListener('scroll', wake, { passive: true }); document.addEventListener('visibilitychange', wake);
  var T; function again() { clearTimeout(T); T = setTimeout(function () { if (!trail || trail.h !== document.documentElement.scrollHeight || +trail.el.getAttribute('width') !== document.documentElement.clientWidth) plan(); }, 250); }
  function ready() { plan(); new ResizeObserver(again).observe(main); addEventListener('resize', again); wake(); }
  if (document.readyState === 'complete') ready(); else addEventListener('load', ready);
})();
