/**
 * Dual-Banner Velvet Blackout Director, Cinematic Slow Zoom-In/Zoom-Out,
 * & Serene Midnight Royal-Blue AI Orchestration Neural Constellation (v4.0)
 * for zaidamin.org (.lighthouse-banner-frame / #hero-banner-stage)
 *
 * Design Grammar:
 * - Midnight Royal Sapphire Harmony: deeper, richer nocturnal royal-blue hall atmosphere
 * - Cinematic Slow Zoom-In & Zoom-Out on BOTH banners synchronized with velvet dip-to-black transitions
 * - Golden Ratio spatial balance: 61.8% living scholarly constellation (left) | 38.2% conductor & baton (right)
 * - 14 Authentic Research Keywords gliding slowly, randomly, and gracefully with zero label collision
 * - Anti-AI-Slop restraint: warm champagne gold & quiet celestial silver, zero neon clutter
 */
(function () {
  'use strict';

  const stage = document.getElementById('hero-banner-stage');
  if (!stage) return;

  const slideStorm = stage.querySelector('.banner-slide-storm');
  const slideConductor = stage.querySelector('.banner-slide-conductor');
  const stormQuote = slideStorm ? slideStorm.querySelector('.storm-quote-overlay') : null;
  const curtain = document.getElementById('banner-blackout-curtain');
  const canvas = document.getElementById('conductor-neural-canvas');
  const dots = Array.from(stage.querySelectorAll('.banner-stage-dot'));

  if (!slideStorm || !slideConductor || !curtain || !canvas) return;

  const ctx = canvas.getContext('2d');
  if (!ctx) return;

  const prefersReducedMotion =
    window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const motionScale = prefersReducedMotion ? 0.6 : 1.0;

  // ============================================================================
  // 1. CINEMATIC DIP-TO-BLACK & SLOW ZOOM-IN / ZOOM-OUT DIRECTOR (BOTH BANNERS)
  // ============================================================================
  const initialAttr = Number(stage.getAttribute('data-active-slide'));
  let activeSlide = initialAttr === 0 || initialAttr === 1 ? initialAttr : 1; // Default 1 = Conductor Orchestra first
  let isTransitioning = false;
  let cycleTimer = null;

  const TIMING = {
    stormFallbackHoldMs: 14500, // Used only if storm quote overlay is hidden in CMS
    postQuoteBreathMs: 2400,    // Serene unobstructed storm hold AFTER quote fully finishes before transitioning
    conductorHoldMs: 17000,     // Serene hold on Conductor to appreciate slow orchestral neural motion
    blackOutMs: 1200,           // Smooth fade to midnight velvet + transition zoom
    blackBeatMs: 240,           // Quiet cinematic beat in darkness while swapping scenes
    blackInMs: 1400             // Smooth reveal + transition zoom settle
  };

  function restartStormQuoteAnimation() {
    if (!stormQuote) return;
    stormQuote.classList.remove('is-quote-playing');
    void stormQuote.offsetWidth; // cleanly reset CSS animation timeline to 0%
    stormQuote.classList.add('is-quote-playing');
  }

  function stopStormQuoteAnimation() {
    if (!stormQuote) return;
    stormQuote.classList.remove('is-quote-playing');
  }

  // Wait for the Storm quote animation to COMPLETE naturally (never cut mid-animation!)
  if (stormQuote) {
    stormQuote.addEventListener('animationend', (e) => {
      if (e.animationName !== 'quoteDriftFade') return;
      if (activeSlide !== 0 || isTransitioning) return;
      if (cycleTimer) {
        clearTimeout(cycleTimer);
        cycleTimer = null;
      }
      // Let pure unobstructed storm & lighthouse sweep linger gracefully for ~2.4s before dipping to black
      cycleTimer = setTimeout(() => {
        if (activeSlide !== 0 || isTransitioning) return;
        if (document.hidden || !isBannerInView) {
          restartStormQuoteAnimation();
          return;
        }
        transitionToSlide(1);
      }, TIMING.postQuoteBreathMs);
    });
  }

  function getSlideEl(index) {
    return index === 0 ? slideStorm : slideConductor;
  }

  function startTransitionExitZoom(slideEl) {
    if (!slideEl) return;
    slideEl.classList.remove('is-zoom-enter-start', 'is-zoom-enter-settle');
    slideEl.classList.add('is-zoom-out-exit');
  }

  function primeTransitionEnterZoom(slideEl) {
    if (!slideEl) return;
    slideEl.classList.remove('is-zoom-out-exit', 'is-zoom-enter-settle');
    slideEl.classList.add('is-zoom-enter-start');
    void slideEl.offsetWidth; // commit scale(1.048) silently behind blackout
  }

  function settleTransitionEnterZoom(slideEl) {
    if (!slideEl) return;
    slideEl.classList.remove('is-zoom-enter-start');
    slideEl.classList.add('is-zoom-enter-settle');
  }

  function clearTransitionZoom(slideEl) {
    if (!slideEl) return;
    slideEl.classList.remove('is-zoom-out-exit', 'is-zoom-enter-start', 'is-zoom-enter-settle');
  }

  function updateSlideIndicators(index) {
    dots.forEach((dot) => {
      const target = Number(dot.getAttribute('data-target-slide'));
      const active = target === index;
      dot.classList.toggle('is-active', active);
      dot.setAttribute('aria-selected', active ? 'true' : 'false');
    });
  }

  function scheduleNextTransition() {
    if (cycleTimer) {
      clearTimeout(cycleTimer);
      cycleTimer = null;
    }
    // On Slide 0 with quote enabled, transition is strictly driven by quote `animationend`
    // so the storm & Qur'an quote animation NEVER gets cut mid-way.
    if (activeSlide === 0) {
      if (stormQuote) {
        return;
      }
      cycleTimer = setTimeout(() => {
        if (document.hidden || !isBannerInView) {
          scheduleNextTransition();
          return;
        }
        transitionToSlide(1);
      }, TIMING.stormFallbackHoldMs);
      return;
    }

    // On Slide 1 (Conductor), hold serenely and defer gently if user is hovering the neural field
    cycleTimer = setTimeout(() => {
      if (document.hidden || !isBannerInView || (activeSlide === 1 && pointer.active)) {
        scheduleNextTransition();
        return;
      }
      transitionToSlide(0);
    }, TIMING.conductorHoldMs);
  }

  function transitionToSlide(targetIndex) {
    if (isTransitioning || targetIndex === activeSlide) return;
    isTransitioning = true;
    if (cycleTimer) {
      clearTimeout(cycleTimer);
      cycleTimer = null;
    }

    const outgoingEl = getSlideEl(activeSlide);
    const incomingEl = getSlideEl(targetIndex);

    // Phase 1: Outgoing banner gently zooms in while fading into velvet midnight blackout
    startTransitionExitZoom(outgoingEl);
    curtain.classList.remove('is-revealing');
    curtain.classList.add('is-blackout');

    setTimeout(() => {
      // Phase 2: Swap scenes silently during the velvet blackout beat
      activeSlide = targetIndex;

      stage.setAttribute('data-active-slide', String(activeSlide));

      slideStorm.classList.toggle('is-active', activeSlide === 0);
      slideStorm.setAttribute('aria-hidden', activeSlide === 0 ? 'false' : 'true');

      slideConductor.classList.toggle('is-active', activeSlide === 1);
      slideConductor.setAttribute('aria-hidden', activeSlide === 1 ? 'false' : 'true');

      clearTransitionZoom(outgoingEl);
      primeTransitionEnterZoom(incomingEl);
      updateSlideIndicators(activeSlide);

      if (activeSlide === 1) {
        stopStormQuoteAnimation();
        resizeCanvas(true);
        reseedDynamicWalkers();
        triggerBatonGenesisCascade();
        ensureNeuralLoop();
      } else {
        stopStormQuoteAnimation();
      }

      // Phase 3: Incoming banner smoothly zooms out to steady scale(1) as curtain reveals, then stays still
      setTimeout(() => {
        settleTransitionEnterZoom(incomingEl);
        curtain.classList.remove('is-blackout');
        curtain.classList.add('is-revealing');

        if (activeSlide === 0) {
          // Start full Storm & Qur'an quote animation cleanly from 0% right as Storm emerges!
          restartStormQuoteAnimation();
        }

        setTimeout(() => {
          curtain.classList.remove('is-revealing');
          clearTransitionZoom(incomingEl);
          isTransitioning = false;
          scheduleNextTransition();
        }, Math.max(TIMING.blackInMs, 1560));
      }, TIMING.blackBeatMs);
    }, TIMING.blackOutMs);
  }

  dots.forEach((dot) => {
    dot.addEventListener('click', () => {
      const target = Number(dot.getAttribute('data-target-slide'));
      if (!Number.isNaN(target) && target !== activeSlide) {
        transitionToSlide(target);
      }
    });
  });

  // ============================================================================
  // 2. SERENE AI ORCHESTRATION NEURAL CONSTELLATION ENGINE (SLIDE 1)
  // ============================================================================
  let width = 0;
  let height = 0;
  let dpr = 1;
  let isBannerInView = true;
  let rafId = null;
  let lastTimestamp = 0;
  let elapsed = 0;

  // Natural banner-conductor dimensions (2048 x 790), exact baton tip at (1146, 236)
  const IMG_W = 2048;
  const IMG_H = 790;
  const BATON_IMG_X = 1146;
  const BATON_IMG_Y = 236;

  let batonTip = { x: 0, y: 0 };
  let fieldBounds = { left: 24, right: 600, top: 34, bottom: 420, w: 576, h: 386 };

  /**
   * 14 Authentic Research Keywords reflecting Dr. Zaid Amin's scholarly profile:
   * - Primary focal anchor near baton tip: AI Orchestration (tier 1)
   * - Remaining 13 signature research domains arranged across the left 61.8% Golden Ratio zone,
   *   slowly & gracefully roaming with continuous label-box repulsion.
   */
  const KEYWORD_SPECS = [
    { label: 'AI Orchestration',              u: 0.86, v: 0.25, tier: 1, mobile: true  },
    { label: 'Behaviour & Social Computing',  u: 0.24, v: 0.11, tier: 2, mobile: true  },
    { label: 'Attention-Based Design',        u: 0.60, v: 0.10, tier: 2, mobile: false },
    { label: 'Human-Computer Interaction',    u: 0.20, v: 0.29, tier: 2, mobile: true  },
    { label: 'Algorithmic Agency',            u: 0.54, v: 0.32, tier: 2, mobile: true  },
    { label: 'Persuasive Technology',         u: 0.82, v: 0.45, tier: 2, mobile: false },
    { label: 'Digital Ethics',                u: 0.14, v: 0.49, tier: 2, mobile: true  },
    { label: 'Cognitive Interventions',       u: 0.44, v: 0.52, tier: 2, mobile: false },
    { label: 'Trustworthy AI',                u: 0.76, v: 0.62, tier: 2, mobile: true  },
    { label: 'Information Sharing Behaviour', u: 0.24, v: 0.70, tier: 2, mobile: false },
    { label: 'Digital Heritage',              u: 0.57, v: 0.72, tier: 2, mobile: false },
    { label: 'Green & Sustainable AI',        u: 0.18, v: 0.90, tier: 2, mobile: true  },
    { label: 'AI Governance',                 u: 0.49, v: 0.92, tier: 2, mobile: true  },
    { label: 'Human-Centered Design',         u: 0.81, v: 0.89, tier: 2, mobile: false }
  ];

  let nodes = [];
  let keywordCount = 0;
  let walkers = [];
  let ripples = [];
  let batonPulses = [];
  let batonPulseCooldown = 3.2;

  // Interactive smooth pointer state (silky damped mouse-follow neural field)
  const pointer = {
    active: false,
    targetX: 0,
    targetY: 0,
    x: 0,
    y: 0,
    strength: 0,
    lastConductTime: 0
  };

  stage.addEventListener(
    'pointermove',
    (e) => {
      const rect = stage.getBoundingClientRect();
      if (rect.width <= 0 || rect.height <= 0 || width <= 0 || height <= 0) return;
      const sx = ((e.clientX - rect.left) / rect.width) * width;
      const sy = ((e.clientY - rect.top) / rect.height) * height;
      if (!pointer.active) {
        pointer.x = sx;
        pointer.y = sy;
      }
      pointer.targetX = sx;
      pointer.targetY = sy;
      pointer.active = true;
    },
    { passive: true }
  );

  stage.addEventListener(
    'pointerleave',
    () => {
      pointer.active = false;
    },
    { passive: true }
  );

  function computeBatonTip(w, h) {
    const imgRatio = IMG_W / IMG_H;
    const boxRatio = w / Math.max(1, h);
    if (boxRatio < imgRatio) {
      const scale = h / IMG_H;
      return {
        x: w - (IMG_W - BATON_IMG_X) * scale,
        y: BATON_IMG_Y * scale
      };
    } else {
      const scale = w / IMG_W;
      const renderedH = IMG_H * scale;
      const offsetY = (h - renderedH) * 0.5;
      return {
        x: BATON_IMG_X * scale,
        y: offsetY + BATON_IMG_Y * scale
      };
    }
  }

  function smoothstep(edge0, edge1, x) {
    const t = Math.max(0, Math.min(1, (x - edge0) / (edge1 - edge0)));
    return t * t * (3 - 2 * t);
  }

  function easeInOutSine(t) {
    return -(Math.cos(Math.PI * t) - 1) / 2;
  }

  function measureLabelWidth(label, tier, isCompact, isMedium) {
    if (!label) return 0;
    ctx.save();
    if (tier === 1) {
      const fs = isCompact ? 13.5 : isMedium ? 15.2 : 17.0;
      ctx.font = `600 ${fs}px "Cormorant Garamond", Georgia, serif`;
      const w = ctx.measureText(label).width;
      ctx.restore();
      return w;
    } else {
      const fs = isCompact ? 9.8 : isMedium ? 10.6 : 11.2;
      ctx.font = `500 ${fs}px "Inter", -apple-system, BlinkMacSystemFont, sans-serif`;
      const w = ctx.measureText(label).width;
      ctx.restore();
      return w;
    }
  }

  function buildNetwork() {
    if (width <= 0 || height <= 0) return;

    batonTip = computeBatonTip(width, height);
    const isCompact = width < 680;
    const isMedium = width < 1024;

    const padLeft = Math.max(28, width * 0.044);
    const fieldRight = Math.max(padLeft + 180, Math.min(width * 0.585, batonTip.x - (isCompact ? 18 : 28)));
    const padTop = Math.max(36, height * 0.118);
    const padBottom = Math.max(54, height * 0.148);

    fieldBounds = {
      left: padLeft,
      right: fieldRight,
      top: padTop,
      bottom: height - padBottom,
      w: fieldRight - padLeft,
      h: Math.max(120, height - padTop - padBottom)
    };

    nodes = [];

    // 1. Serene, Slowly & Randomly Gliding Keyword Nodes
    KEYWORD_SPECS.forEach((spec) => {
      if (isCompact && !spec.mobile) return;
      const labelW = measureLabelWidth(spec.label, spec.tier, isCompact, isMedium);
      const halfW = labelW * 0.5;
      const minX = fieldBounds.left + halfW + 8;
      const maxX = Math.max(minX + 8, fieldBounds.right - halfW - 8);

      const rawX = fieldBounds.left + spec.u * fieldBounds.w;
      const bx = Math.max(minX, Math.min(maxX, rawX));
      const by = fieldBounds.top + spec.v * fieldBounds.h;

      const angle = Math.random() * Math.PI * 2;
      // Slower, serene, elegant floating pace (8 - 15 px/sec)
      const spd = (spec.tier === 1 ? (6.5 + Math.random() * 4.0) : (8.5 + Math.random() * 6.5)) * motionScale;

      nodes.push({
        id: nodes.length,
        label: spec.label,
        labelW: labelW,
        halfW: halfW,
        tier: spec.tier,
        isKeyword: true,
        homeX: bx,
        homeY: by,
        x: bx,
        y: by,
        vx: Math.cos(angle) * spd,
        vy: Math.sin(angle) * spd,
        minSpd: (spec.tier === 1 ? 5.5 : 7.5) * motionScale,
        maxSpd: (spec.tier === 1 ? 11.5 : 16.5) * motionScale,
        turnSeed: Math.random() * Math.PI * 2,
        turnFreq: 0.18 + Math.random() * 0.22,
        wanderTimer: 3.0 + Math.random() * 4.0,
        radius: spec.tier === 1 ? 3.9 : 2.6,
        energy: spec.tier === 1 ? 0.92 : 0.14 + Math.random() * 0.24,
        underlineProg: spec.tier === 1 ? 1.0 : 0.0
      });
    });

    keywordCount = nodes.length;

    // 2. Quiet Ambient Constellation Micro-Nodes (10 on desktop, 6 on mobile — Gestalt Prägnanz)
    const ambientCount = isCompact ? 6 : 10;
    for (let k = 0; k < ambientCount; k++) {
      const u = ((k * 0.61803398875 + Math.random() * 0.2) % 0.96) + 0.02;
      const v = ((k / ambientCount + Math.random() * 0.16) % 0.94) + 0.03;
      const x = fieldBounds.left + u * fieldBounds.w;
      const y = fieldBounds.top + v * fieldBounds.h;
      const angle = Math.random() * Math.PI * 2;
      const spd = (11.0 + Math.random() * 10.0) * motionScale; // Calm 11 - 21 px/sec drift
      nodes.push({
        id: nodes.length,
        label: '',
        labelW: 0,
        halfW: 0,
        tier: 3,
        isKeyword: false,
        homeX: x,
        homeY: y,
        x: x,
        y: y,
        vx: Math.cos(angle) * spd,
        vy: Math.sin(angle) * spd,
        minSpd: 9.0 * motionScale,
        maxSpd: 22.0 * motionScale,
        turnSeed: Math.random() * Math.PI * 2,
        turnFreq: 0.16 + Math.random() * 0.22,
        wanderTimer: 2.8 + Math.random() * 3.8,
        radius: 1.45 + Math.random() * 0.65,
        energy: Math.random() * 0.2,
        underlineProg: 0
      });
    }

    reseedDynamicWalkers();
    ripples = [];
    batonPulses = [];
  }

  function findDynamicNeighbors(nodeIdx, maxDist) {
    const src = nodes[nodeIdx];
    const results = [];
    for (let j = 0; j < nodes.length; j++) {
      if (j === nodeIdx) continue;
      const d = Math.hypot(src.x - nodes[j].x, src.y - nodes[j].y);
      if (d <= maxDist) {
        results.push({ id: j, d });
      }
    }
    results.sort((a, b) => a.d - b.d);
    return results.slice(0, 4);
  }

  function pickNextTarget(currentIdx, prevIdx) {
    const linkRadius = Math.hypot(fieldBounds.w, fieldBounds.h) * 0.28;
    let neighbors = findDynamicNeighbors(currentIdx, linkRadius);
    if (neighbors.length === 0) {
      neighbors = findDynamicNeighbors(currentIdx, linkRadius * 1.8);
    }
    if (neighbors.length === 0) return (currentIdx + 1) % nodes.length;

    let pool = neighbors.filter((nb) => nb.id !== prevIdx);
    if (pool.length === 0) pool = neighbors;

    const weighted = [];
    pool.forEach((nb) => {
      weighted.push(nb.id);
      if (nodes[nb.id].isKeyword) weighted.push(nb.id);
    });
    return weighted[Math.floor(Math.random() * weighted.length)];
  }

  function reseedDynamicWalkers() {
    walkers = [];
    if (nodes.length < 2) return;
    const isCompact = width < 680;
    const walkerCount = isCompact ? 4 : 6;

    for (let w = 0; w < walkerCount; w++) {
      const start = Math.floor(Math.random() * nodes.length);
      const next = pickNextTarget(start, -1);
      walkers.push({
        from: start,
        to: next,
        prev: -1,
        progress: Math.random() * 0.85,
        speed: (0.24 + Math.random() * 0.17) * motionScale, // Serene, graceful ~2.4s - 4.1s per hop
        warmGold: w % 3 !== 2,
        curveSign: (Math.random() > 0.5 ? 1 : -1) * (0.04 + Math.random() * 0.07)
      });
    }
  }

  function triggerBatonGenesisCascade() {
    if (!nodes.length) return;
    batonPulses.push({
      targetNode: 0,
      progress: 0,
      speed: 0.48 * motionScale
    });
    ripples.push({
      x: batonTip.x,
      y: batonTip.y,
      r: 2.5,
      maxR: 26,
      alpha: 0.46,
      warmGold: true
    });
  }

  function resizeCanvas(forceRebuild) {
    // Use unscaled clientWidth / clientHeight so CSS slow zoom-in/zoom-out never triggers jitter
    const newW = Math.round(stage.clientWidth);
    const newH = Math.round(stage.clientHeight);
    if (newW <= 0 || newH <= 0) return;

    dpr = Math.min(window.devicePixelRatio || 1, 2);
    if (forceRebuild || newW !== width || newH !== height) {
      width = newW;
      height = newH;
      canvas.width = Math.round(width * dpr);
      canvas.height = Math.round(height * dpr);
      canvas.style.width = width + 'px';
      canvas.style.height = height + 'px';
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      buildNetwork();
    }
  }

  function drawNeuralFrame(timestamp) {
    rafId = null;
    if (activeSlide !== 1 || !isBannerInView || document.hidden) {
      lastTimestamp = 0;
      return;
    }

    if (width === 0 || height === 0) {
      resizeCanvas(true);
    }

    const dt = lastTimestamp ? Math.min((timestamp - lastTimestamp) / 1000, 0.05) : 0.016;
    lastTimestamp = timestamp;
    elapsed += dt;

    ctx.clearRect(0, 0, width, height);

    const isCompact = width < 680;
    const isMedium = width < 1024;
    const linkRadius = Math.hypot(fieldBounds.w, fieldBounds.h) * (isCompact ? 0.32 : 0.25);

    // Smoothly damp pointer tracking & hover fade-in/out
    const ptrFollow = 1 - Math.exp(-dt * 9.5);
    pointer.x += (pointer.targetX - pointer.x) * ptrFollow;
    pointer.y += (pointer.targetY - pointer.y) * ptrFollow;
    const targetStrength = pointer.active ? 1 : 0;
    pointer.strength += (targetStrength - pointer.strength) * (1 - Math.exp(-dt * 6.5));

    // Clamp magnetic focal point gracefully inside the left 61.8% Golden Ratio zone
    const magX = Math.max(fieldBounds.left, Math.min(fieldBounds.right + 16, pointer.x));
    const magY = Math.max(fieldBounds.top, Math.min(fieldBounds.bottom, pointer.y));

    // ------------------------------------------------------------------------
    // 1. SERENE, SLOW RANDOM ROAMING + SILKY MOUSE-FOLLOW MAGNETIC MOTION
    // ------------------------------------------------------------------------
    for (let i = 0; i < nodes.length; i++) {
      const n = nodes[i];

      n.wanderTimer -= dt;
      if (n.wanderTimer <= 0) {
        const deltaAngle = (Math.random() - 0.5) * 1.1;
        const c = Math.cos(deltaAngle);
        const s = Math.sin(deltaAngle);
        const nvx = n.vx * c - n.vy * s;
        const nvy = n.vx * s + n.vy * c;
        n.vx = nvx;
        n.vy = nvy;
        n.wanderTimer = 3.0 + Math.random() * 4.0;
      }

      const steer = Math.sin(elapsed * n.turnFreq + n.turnSeed) * 0.32 * dt;
      const cosS = Math.cos(steer);
      const sinS = Math.sin(steer);
      const tvx = n.vx * cosS - n.vy * sinS;
      const tvy = n.vx * sinS + n.vy * cosS;
      n.vx = tvx;
      n.vy = tvy;

      // Keep "AI Orchestration" softly poised near the conductor's baton tip
      if (n.tier === 1) {
        const dxH = n.homeX - n.x;
        const dyH = n.homeY - n.y;
        const distH = Math.hypot(dxH, dyH);
        if (distH > 46) {
          n.vx += (dxH / distH) * 12 * dt;
          n.vy += (dyH / distH) * 12 * dt;
        }
      }

      // Smooth magnetic follow toward hovered mouse cursor (Anti-AI-Slop: poised, gentle, non-clumping)
      if (pointer.strength > 0.01) {
        const pdx = magX - n.x;
        const pdy = magY - n.y;
        const pDist = Math.hypot(pdx, pdy);
        const attractR = n.isKeyword ? 240 : 230;
        const orbitR = n.isKeyword ? 56 : 32;
        if (pDist > 1 && pDist < attractR) {
          const prox = 1 - pDist / attractR;
          if (pDist > orbitR) {
            // Smooth pull toward cursor + delicate tangential orbital flow
            const pull = (n.isKeyword ? 28 : 48) * prox * pointer.strength * dt;
            const ux = pdx / pDist;
            const uy = pdy / pDist;
            n.vx += (ux * pull) + (-uy * pull * 0.24);
            n.vy += (uy * pull) + (ux * pull * 0.24);
          } else {
            // Soft cushion so nodes orbit gracefully around cursor without clumping into a single point
            const repel = (1 - pDist / orbitR) * (n.isKeyword ? 22 : 34) * pointer.strength * dt;
            n.vx -= (pdx / pDist) * repel;
            n.vy -= (pdy / pDist) * repel;
          }

          // Softly illuminate hovered keywords into champagne gold
          if (n.isKeyword && pDist < 145) {
            const hoverGlow = (1 - pDist / 145) * pointer.strength;
            n.energy = Math.max(n.energy, 0.35 + hoverGlow * 0.65);
          }
        }
      }

      // Smooth elliptical label-box repulsion so all 14 terms stay effortlessly readable & non-overlapping
      if (n.isKeyword) {
        for (let j = 0; j < keywordCount; j++) {
          if (i === j) continue;
          const other = nodes[j];
          const dx = n.x - other.x;
          const dy = n.y - other.y;
          const padX = n.halfW + other.halfW + 22;
          const padY = 33;
          const nxNorm = dx / padX;
          const nyNorm = dy / padY;
          const ellipDist = Math.hypot(nxNorm, nyNorm);
          if (ellipDist > 0.001 && ellipDist < 1.18) {
            const strength = (1.18 - ellipDist) * 48 * dt;
            n.vx += (nxNorm / ellipDist) * strength;
            n.vy += (nyNorm / ellipDist) * strength;
          }
        }
      } else {
        for (let k = 0; k < keywordCount; k++) {
          const kw = nodes[k];
          const dx = n.x - kw.x;
          const dy = n.y - kw.y;
          const distSq = dx * dx + dy * dy;
          const safeR = 42;
          if (distSq > 1 && distSq < safeR * safeR) {
            const dist = Math.sqrt(distSq);
            const push = ((safeR - dist) / safeR) * 18 * dt;
            n.vx += (dx / dist) * push;
            n.vy += (dy / dist) * push;
          }
        }
      }

      const hoverBoost = pointer.strength > 0.05 ? 1 + pointer.strength * 0.65 : 1;
      const curSpd = Math.hypot(n.vx, n.vy);
      if (curSpd > n.maxSpd * hoverBoost) {
        n.vx = (n.vx / curSpd) * (n.maxSpd * hoverBoost);
        n.vy = (n.vy / curSpd) * (n.maxSpd * hoverBoost);
      } else if (curSpd > 0.01 && curSpd < n.minSpd) {
        n.vx = (n.vx / curSpd) * n.minSpd;
        n.vy = (n.vy / curSpd) * n.minSpd;
      }

      n.x += n.vx * dt;
      n.y += n.vy * dt;

      if (n.isKeyword) {
        const minX = fieldBounds.left + n.halfW + 8;
        const maxX = Math.max(minX + 8, fieldBounds.right - n.halfW - 8);
        const minY = fieldBounds.top + 8;
        const maxY = fieldBounds.bottom - 4;

        if (n.x < minX) {
          n.x = minX;
          n.vx = Math.abs(n.vx);
        } else if (n.x > maxX) {
          n.x = maxX;
          n.vx = -Math.abs(n.vx);
        }
        if (n.y < minY) {
          n.y = minY;
          n.vy = Math.abs(n.vy);
        } else if (n.y > maxY) {
          n.y = maxY;
          n.vy = -Math.abs(n.vy);
        }

        const floor = n.tier === 1 ? 0.42 : 0.0;
        if (n.energy > floor) {
          n.energy = Math.max(floor, n.energy - dt * 0.20);
        }
        const targetUnderline = n.tier === 1 ? 1.0 : n.energy > 0.22 ? 1.0 : 0.0;
        n.underlineProg += (targetUnderline - n.underlineProg) * Math.min(1, dt * 2.8);
      } else {
        // Keep ambient micro-dots cleanly framed above the bottom-left scene switcher dashes
        if (n.x < fieldBounds.left) {
          n.x = fieldBounds.left;
          n.vx = Math.abs(n.vx);
        } else if (n.x > fieldBounds.right + 10) {
          n.x = fieldBounds.right + 10;
          n.vx = -Math.abs(n.vx);
        }
        if (n.y < fieldBounds.top) {
          n.y = fieldBounds.top;
          n.vy = Math.abs(n.vy);
        } else if (n.y > fieldBounds.bottom - 4) {
          n.y = fieldBounds.bottom - 4;
          n.vy = -Math.abs(n.vy);
        }

        if (n.energy > 0) {
          n.energy = Math.max(0, n.energy - dt * 0.30);
        }
      }
    }

    // ------------------------------------------------------------------------
    // 2. CONDUCTOR BATON-TIP ORCHESTRATION IMPULSE
    // ------------------------------------------------------------------------
    batonPulseCooldown -= dt;
    if (batonPulseCooldown <= 0) {
      triggerBatonGenesisCascade();
      batonPulseCooldown = 3.4 + Math.random() * 1.8;
    }

    if (nodes.length > 0 && batonTip.x > 0) {
      const hub = nodes[0];
      const batonBreath = 0.5 + 0.5 * Math.sin(elapsed * 1.3);

      const filGrad = ctx.createLinearGradient(batonTip.x, batonTip.y, hub.x, hub.y);
      filGrad.addColorStop(0, `rgba(252, 224, 155, ${(0.34 + batonBreath * 0.18).toFixed(3)})`);
      filGrad.addColorStop(0.55, 'rgba(212, 175, 55, 0.16)');
      filGrad.addColorStop(1, 'rgba(212, 175, 55, 0.30)');
      ctx.beginPath();
      ctx.moveTo(batonTip.x, batonTip.y);
      ctx.lineTo(hub.x, hub.y);
      ctx.strokeStyle = filGrad;
      ctx.lineWidth = 0.95;
      ctx.stroke();

      const tipR = 10 + batonBreath * 4.5;
      const tipGlow = ctx.createRadialGradient(batonTip.x, batonTip.y, 0, batonTip.x, batonTip.y, tipR);
      tipGlow.addColorStop(0, `rgba(255, 250, 232, ${(0.64 + batonBreath * 0.22).toFixed(3)})`);
      tipGlow.addColorStop(0.42, 'rgba(212, 175, 55, 0.18)');
      tipGlow.addColorStop(1, 'rgba(212, 175, 55, 0)');
      ctx.beginPath();
      ctx.arc(batonTip.x, batonTip.y, tipR, 0, Math.PI * 2);
      ctx.fillStyle = tipGlow;
      ctx.fill();
    }

    // ------------------------------------------------------------------------
    // 3. DYNAMIC PROXIMITY TOPOLOGY (Edges Organically Form & Dissolve)
    // ------------------------------------------------------------------------
    const connCounts = new Uint8Array(nodes.length);

    for (let i = 0; i < nodes.length; i++) {
      const na = nodes[i];
      const maxConnA = na.isKeyword ? 3 : 3;
      if (connCounts[i] >= maxConnA) continue;

      for (let j = i + 1; j < nodes.length; j++) {
        const nb = nodes[j];
        const maxConnB = nb.isKeyword ? 3 : 3;
        if (connCounts[j] >= maxConnB) continue;

        const dist = Math.hypot(na.x - nb.x, na.y - nb.y);
        if (dist > linkRadius) continue;

        const proximity = 1 - smoothstep(linkRadius * 0.22, linkRadius, dist);
        if (proximity <= 0.02) continue;

        connCounts[i]++;
        connCounts[j]++;

        const energyBoost = (na.energy + nb.energy) * 0.16;
        const isGoldEdge = na.isKeyword || nb.isKeyword;
        const alpha = Math.min(0.42, proximity * (isGoldEdge ? 0.20 : 0.13) + energyBoost * proximity);

        ctx.beginPath();
        ctx.moveTo(na.x, na.y);
        ctx.lineTo(nb.x, nb.y);
        ctx.strokeStyle = isGoldEdge
          ? `rgba(212, 175, 55, ${alpha.toFixed(3)})`
          : `rgba(186, 230, 253, ${alpha.toFixed(3)})`;
        ctx.lineWidth = energyBoost > 0.12 ? 1.0 : 0.72;
        ctx.stroke();
      }
    }

    // ------------------------------------------------------------------------
    // 4. BATON GENESIS PULSES
    // ------------------------------------------------------------------------
    for (let i = batonPulses.length - 1; i >= 0; i--) {
      const bp = batonPulses[i];
      bp.progress += dt * bp.speed;
      const target = nodes[bp.targetNode];
      if (!target || bp.progress >= 1) {
        if (target) {
          target.energy = 1.0;
          ripples.push({ x: target.x, y: target.y, r: target.radius, maxR: 25, alpha: 0.44, warmGold: true });
          if (walkers.length > 0) {
            const w = walkers[Math.floor(Math.random() * walkers.length)];
            w.prev = -1;
            w.from = 0;
            w.to = pickNextTarget(0, -1);
            w.progress = 0;
            w.warmGold = true;
          }
        }
        batonPulses.splice(i, 1);
        continue;
      }

      const pHead = easeInOutSine(bp.progress);
      const pTail = easeInOutSine(Math.max(0, bp.progress - 0.28));
      const hx = batonTip.x + (target.x - batonTip.x) * pHead;
      const hy = batonTip.y + (target.y - batonTip.y) * pHead;
      const tx = batonTip.x + (target.x - batonTip.x) * pTail;
      const ty = batonTip.y + (target.y - batonTip.y) * pTail;

      const tGrad = ctx.createLinearGradient(tx, ty, hx, hy);
      tGrad.addColorStop(0, 'rgba(212, 175, 55, 0)');
      tGrad.addColorStop(1, 'rgba(254, 240, 199, 0.92)');
      ctx.beginPath();
      ctx.moveTo(tx, ty);
      ctx.lineTo(hx, hy);
      ctx.strokeStyle = tGrad;
      ctx.lineWidth = 1.75;
      ctx.lineCap = 'round';
      ctx.stroke();

      const glow = ctx.createRadialGradient(hx, hy, 0, hx, hy, 9.5);
      glow.addColorStop(0, 'rgba(255, 251, 235, 0.95)');
      glow.addColorStop(0.45, 'rgba(212, 175, 55, 0.34)');
      glow.addColorStop(1, 'rgba(212, 175, 55, 0)');
      ctx.beginPath();
      ctx.arc(hx, hy, 9.5, 0, Math.PI * 2);
      ctx.fillStyle = glow;
      ctx.fill();
    }

    // ------------------------------------------------------------------------
    // 5. SERENE RANDOM SYNAPTIC WALKERS (Silky Curved Bézier Trails)
    // ------------------------------------------------------------------------
    for (let i = 0; i < walkers.length; i++) {
      const w = walkers[i];
      w.progress += dt * w.speed;

      if (w.progress >= 1) {
        const arrived = nodes[w.to];
        if (arrived) {
          arrived.energy = 1.0;
          if (arrived.isKeyword) {
            ripples.push({
              x: arrived.x,
              y: arrived.y,
              r: arrived.radius,
              maxR: arrived.tier === 1 ? 24 : 18,
              alpha: 0.40,
              warmGold: w.warmGold
            });
          }
        }

        const nextTarget = pickNextTarget(w.to, w.from);
        w.prev = w.from;
        w.from = w.to;
        w.to = nextTarget;
        w.progress = 0;
        w.speed = (0.24 + Math.random() * 0.17) * motionScale;
        w.curveSign = (Math.random() > 0.5 ? 1 : -1) * (0.04 + Math.random() * 0.07);
      }

      const nFrom = nodes[w.from];
      const nTo = nodes[w.to];
      if (!nFrom || !nTo) continue;

      const midX = (nFrom.x + nTo.x) * 0.5;
      const midY = (nFrom.y + nTo.y) * 0.5;
      const edx = nTo.x - nFrom.x;
      const edy = nTo.y - nFrom.y;
      const ctrlX = midX - edy * w.curveSign;
      const ctrlY = midY + edx * w.curveSign;

      function quadPt(t) {
        const mt = 1 - t;
        return {
          x: mt * mt * nFrom.x + 2 * mt * t * ctrlX + t * t * nTo.x,
          y: mt * mt * nFrom.y + 2 * mt * t * ctrlY + t * t * nTo.y
        };
      }

      const activeEdgeAlpha = Math.sin(Math.min(1, w.progress) * Math.PI) * 0.34;
      if (activeEdgeAlpha > 0.01) {
        ctx.beginPath();
        ctx.moveTo(nFrom.x, nFrom.y);
        ctx.quadraticCurveTo(ctrlX, ctrlY, nTo.x, nTo.y);
        ctx.strokeStyle = w.warmGold
          ? `rgba(252, 224, 155, ${activeEdgeAlpha.toFixed(3)})`
          : `rgba(186, 230, 253, ${activeEdgeAlpha.toFixed(3)})`;
        ctx.lineWidth = 1.0;
        ctx.stroke();
      }

      const pHead = easeInOutSine(Math.min(1, w.progress));
      const pMid = easeInOutSine(Math.max(0, w.progress - 0.12));
      const pTail = easeInOutSine(Math.max(0, w.progress - 0.24));

      const ptHead = quadPt(pHead);
      const ptMid = quadPt(pMid);
      const ptTail = quadPt(pTail);
      const hx = ptHead.x;
      const hy = ptHead.y;
      const tx = ptTail.x;
      const ty = ptTail.y;

      const trailGrad = ctx.createLinearGradient(tx, ty, hx, hy);
      if (w.warmGold) {
        trailGrad.addColorStop(0, 'rgba(212, 175, 55, 0)');
        trailGrad.addColorStop(0.65, 'rgba(212, 175, 55, 0.45)');
        trailGrad.addColorStop(1, 'rgba(254, 243, 199, 0.92)');
      } else {
        trailGrad.addColorStop(0, 'rgba(125, 211, 252, 0)');
        trailGrad.addColorStop(0.65, 'rgba(186, 230, 253, 0.38)');
        trailGrad.addColorStop(1, 'rgba(240, 249, 255, 0.86)');
      }
      ctx.beginPath();
      ctx.moveTo(tx, ty);
      ctx.quadraticCurveTo(ptMid.x, ptMid.y, hx, hy);
      ctx.strokeStyle = trailGrad;
      ctx.lineWidth = 1.7;
      ctx.lineCap = 'round';
      ctx.stroke();

      const headGlow = ctx.createRadialGradient(hx, hy, 0, hx, hy, 8.0);
      if (w.warmGold) {
        headGlow.addColorStop(0, 'rgba(255, 252, 240, 0.96)');
        headGlow.addColorStop(0.42, 'rgba(212, 175, 55, 0.36)');
        headGlow.addColorStop(1, 'rgba(212, 175, 55, 0)');
      } else {
        headGlow.addColorStop(0, 'rgba(240, 249, 255, 0.94)');
        headGlow.addColorStop(0.42, 'rgba(125, 211, 252, 0.30)');
        headGlow.addColorStop(1, 'rgba(125, 211, 252, 0)');
      }
      ctx.beginPath();
      ctx.arc(hx, hy, 8.0, 0, Math.PI * 2);
      ctx.fillStyle = headGlow;
      ctx.fill();
    }

    // ------------------------------------------------------------------------
    // 6. HARMONIC RESONANCE RIPPLES
    // ------------------------------------------------------------------------
    for (let i = ripples.length - 1; i >= 0; i--) {
      const rp = ripples[i];
      rp.r += dt * 10.5 * motionScale;
      rp.alpha -= dt * 0.20 * motionScale;
      if (rp.alpha <= 0 || rp.r >= rp.maxR) {
        ripples.splice(i, 1);
        continue;
      }
      ctx.beginPath();
      ctx.arc(rp.x, rp.y, rp.r, 0, Math.PI * 2);
      ctx.strokeStyle = rp.warmGold
        ? `rgba(212, 175, 55, ${rp.alpha.toFixed(3)})`
        : `rgba(186, 230, 253, ${rp.alpha.toFixed(3)})`;
      ctx.lineWidth = 0.8;
      ctx.stroke();
    }

    // ------------------------------------------------------------------------
    // 7. CONSTELLATION NODES & SERENE EDITORIAL RESEARCH KEYWORDS
    // ------------------------------------------------------------------------
    for (let i = 0; i < nodes.length; i++) {
      const n = nodes[i];
      const e = n.energy;

      if (n.isKeyword || e > 0.08) {
        const auraR = n.radius * (n.tier === 1 ? 4.8 : 3.8) + e * 7.5;
        const aura = ctx.createRadialGradient(n.x, n.y, 0, n.x, n.y, auraR);
        const auraAlpha = (n.isKeyword ? 0.16 : 0.08) + e * 0.34;
        aura.addColorStop(0, `rgba(252, 224, 155, ${auraAlpha.toFixed(3)})`);
        aura.addColorStop(0.5, `rgba(212, 175, 55, ${(auraAlpha * 0.35).toFixed(3)})`);
        aura.addColorStop(1, 'rgba(212, 175, 55, 0)');
        ctx.beginPath();
        ctx.arc(n.x, n.y, auraR, 0, Math.PI * 2);
        ctx.fillStyle = aura;
        ctx.fill();
      }

      ctx.beginPath();
      ctx.arc(n.x, n.y, n.radius + e * 0.7, 0, Math.PI * 2);
      if (n.isKeyword) {
        ctx.fillStyle =
          e > 0.28
            ? `rgba(254, 243, 199, ${(0.86 + e * 0.14).toFixed(3)})`
            : 'rgba(212, 175, 55, 0.80)';
      } else {
        ctx.fillStyle = `rgba(186, 220, 248, ${(0.34 + e * 0.50).toFixed(3)})`;
      }
      ctx.fill();

      if (n.isKeyword && n.label) {
        ctx.save();
        if (n.tier === 1) {
          const fs = isCompact ? 13.5 : isMedium ? 15.2 : 17.0;
          ctx.font = `600 ${fs}px "Cormorant Garamond", Georgia, serif`;
        } else {
          const fs = isCompact ? 9.8 : isMedium ? 10.6 : 11.2;
          ctx.font = `500 ${fs}px "Inter", -apple-system, BlinkMacSystemFont, sans-serif`;
        }

        const rCol = Math.round(202 + (254 - 202) * e);
        const gCol = Math.round(216 + (232 - 216) * e);
        const bCol = Math.round(234 + (165 - 234) * e);
        const textAlpha = (n.tier === 1 ? 0.90 : 0.65) + e * (n.tier === 1 ? 0.10 : 0.33);

        ctx.fillStyle = `rgba(${rCol}, ${gCol}, ${bCol}, ${Math.min(1, textAlpha).toFixed(3)})`;
        ctx.shadowColor = 'rgba(3, 25, 43, 0.96)';
        ctx.shadowBlur = 10;
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';

        const tx = n.x;
        const ty = n.y - (n.radius + 10);
        const displayLabel = n.label;
        ctx.fillText(displayLabel, tx, ty);

        if (n.underlineProg > 0.03) {
          const lineW = n.labelW * (n.tier === 1 ? 1.0 : 0.618) * n.underlineProg;
          const lineAlpha = n.tier === 1 ? 0.38 + e * 0.44 : 0.44 * n.underlineProg;
          const lxStart = tx - lineW * 0.5;

          ctx.shadowBlur = 0;
          ctx.beginPath();
          ctx.moveTo(lxStart, ty + 8.5);
          ctx.lineTo(lxStart + lineW, ty + 8.5);
          ctx.strokeStyle = `rgba(212, 175, 55, ${lineAlpha.toFixed(3)})`;
          ctx.lineWidth = 0.8;
          ctx.stroke();
        }

        ctx.restore();
      }
    }

    // ------------------------------------------------------------------------
    // 8. INTERACTIVE POINTER CONSTELLATION FILAMENTS & QUIET GOLD CURSOR HALO
    // ------------------------------------------------------------------------
    if (pointer.strength > 0.02 && pointer.x > 0 && pointer.y > 0) {
      const ptrRadius = isCompact ? 150 : 195;
      const nearby = [];
      for (let i = 0; i < nodes.length; i++) {
        const d = Math.hypot(nodes[i].x - pointer.x, nodes[i].y - pointer.y);
        if (d < ptrRadius) {
          nearby.push({ idx: i, d });
        }
      }
      nearby.sort((a, b) => a.d - b.d);

      const maxLinks = Math.min(5, nearby.length);
      for (let k = 0; k < maxLinks; k++) {
        const item = nearby[k];
        const nd = nodes[item.idx];
        const fade = (1 - smoothstep(ptrRadius * 0.18, ptrRadius, item.d)) * pointer.strength;
        if (fade <= 0.01) continue;

        const pGrad = ctx.createLinearGradient(pointer.x, pointer.y, nd.x, nd.y);
        pGrad.addColorStop(0, `rgba(252, 224, 155, ${(0.42 * fade).toFixed(3)})`);
        pGrad.addColorStop(1, `rgba(212, 175, 55, ${(0.18 * fade).toFixed(3)})`);
        ctx.beginPath();
        ctx.moveTo(pointer.x, pointer.y);
        ctx.lineTo(nd.x, nd.y);
        ctx.strokeStyle = pGrad;
        ctx.lineWidth = 0.85;
        ctx.stroke();
      }

      // Gently dispatch a synaptic ripple from the closest hovered node (throttled for serenity)
      if (nearby.length > 0 && nearby[0].d < 85 && elapsed - pointer.lastConductTime > 1.15 && walkers.length > 0) {
        const hoveredIdx = nearby[0].idx;
        const w = walkers[Math.floor(Math.random() * walkers.length)];
        w.prev = -1;
        w.from = hoveredIdx;
        w.to = pickNextTarget(hoveredIdx, -1);
        w.progress = 0;
        w.warmGold = true;
        pointer.lastConductTime = elapsed;
      }

      // Understated warm-gold conductor focal point at cursor (zero loud neon)
      const pAura = ctx.createRadialGradient(pointer.x, pointer.y, 0, pointer.x, pointer.y, 16);
      pAura.addColorStop(0, `rgba(254, 243, 199, ${(0.45 * pointer.strength).toFixed(3)})`);
      pAura.addColorStop(0.45, `rgba(212, 175, 55, ${(0.14 * pointer.strength).toFixed(3)})`);
      pAura.addColorStop(1, 'rgba(212, 175, 55, 0)');
      ctx.beginPath();
      ctx.arc(pointer.x, pointer.y, 16, 0, Math.PI * 2);
      ctx.fillStyle = pAura;
      ctx.fill();

      ctx.beginPath();
      ctx.arc(pointer.x, pointer.y, 1.8, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(254, 243, 199, ${(0.72 * pointer.strength).toFixed(3)})`;
      ctx.fill();
    }

    rafId = requestAnimationFrame(drawNeuralFrame);
  }

  function ensureNeuralLoop() {
    if (rafId === null && activeSlide === 1 && isBannerInView && !document.hidden) {
      lastTimestamp = 0;
      rafId = requestAnimationFrame(drawNeuralFrame);
    }
  }

  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        isBannerInView = entries[0].isIntersecting;
        if (isBannerInView && activeSlide === 1) {
          ensureNeuralLoop();
        }
      },
      { threshold: 0.02 }
    );
    observer.observe(stage);
  }

  document.addEventListener('visibilitychange', () => {
    if (!document.hidden && activeSlide === 1 && isBannerInView) {
      ensureNeuralLoop();
    }
  });

  let resizeTimer = null;
  window.addEventListener(
    'resize',
    () => {
      if (resizeTimer) clearTimeout(resizeTimer);
      resizeTimer = setTimeout(() => {
        resizeCanvas(true);
      }, 140);
    },
    { passive: true }
  );

  // Initialize cleanly based on initial active slide (default Slide 1 = Orchestra first, then Storm)
  resizeCanvas(true);
  updateSlideIndicators(activeSlide);
  if (activeSlide === 1) {
    stopStormQuoteAnimation();
    triggerBatonGenesisCascade();
    ensureNeuralLoop();
  } else {
    restartStormQuoteAnimation();
  }
  scheduleNextTransition();
})();
