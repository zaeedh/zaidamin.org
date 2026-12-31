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
  const slideRogue = stage.querySelector('.banner-slide-rogue');
  const stormQuote = slideStorm ? slideStorm.querySelector('.storm-quote-overlay') : null;
  const curtain = document.getElementById('banner-blackout-curtain');
  const canvas = document.getElementById('conductor-neural-canvas');
  const rogueCanvas = document.getElementById('rogue-fuse-canvas');
  const dots = Array.from(stage.querySelectorAll('.banner-stage-dot'));

  const enabledSlides = [];
  if (slideConductor) enabledSlides.push(1);
  if (slideStorm) enabledSlides.push(0);
  if (slideRogue) enabledSlides.push(2);
  if (!enabledSlides.length || !curtain) return;

  const ctx = canvas ? canvas.getContext('2d') : null;

  const prefersReducedMotion =
    window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const motionScale = prefersReducedMotion ? 0.6 : 1.0;

  // ============================================================================
  // 1. MULTI-STAGE VELVET BLACKOUT & TRANSITION ZOOM DIRECTOR (CMS-DRIVEN)
  // ============================================================================
  const initialAttr = Number(stage.getAttribute('data-active-slide'));
  let activeSlide = enabledSlides.includes(initialAttr) ? initialAttr : enabledSlides[0];
  let isTransitioning = false;
  let cycleTimer = null;

  function getNextSlide(current) {
    if (enabledSlides.length <= 1) return null;
    const idx = enabledSlides.indexOf(current);
    if (idx === -1) return enabledSlides[0];
    return enabledSlides[(idx + 1) % enabledSlides.length];
  }

  const TIMING = {
    stormFallbackHoldMs: 14500, // Used only if storm quote overlay is hidden in CMS
    postQuoteBreathMs: 2400,    // Serene unobstructed storm hold AFTER quote fully finishes before transitioning
    conductorHoldMs: 17000,     // Serene hold on Conductor to appreciate slow orchestral neural motion
    rogueSequenceSec: 9.8,      // High-velocity 6mm fast cut-to-cut & kinetic masked sweep sequence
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
        const nextIdx = getNextSlide(0);
        if (document.hidden || !isBannerInView || nextIdx === null) {
          restartStormQuoteAnimation();
          return;
        }
        transitionToSlide(nextIdx);
      }, TIMING.postQuoteBreathMs);
    });
  }

  function getSlideEl(index) {
    if (index === 0 && slideStorm) return slideStorm;
    if (index === 2 && slideRogue) return slideRogue;
    if (index === 1 && slideConductor) return slideConductor;
    return null;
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
      if (slideRogue) hydrateRogueMedia(); // Quietly preload Slide 2 clips during Storm hold
      if (stormQuote) {
        return;
      }
      const nextAfterStorm = getNextSlide(0);
      if (nextAfterStorm === null) return;
      cycleTimer = setTimeout(() => {
        if (document.hidden || !isBannerInView) {
          scheduleNextTransition();
          return;
        }
        transitionToSlide(nextAfterStorm);
      }, TIMING.stormFallbackHoldMs);
      return;
    }

    // On Slide 2 (Rogue Nation Putrajaya Chronicle), transition is driven cleanly
    // when the burning fuse completes its full 5-act journey.
    if (activeSlide === 2 && slideRogue) {
      return;
    }

    // On Slide 1 (Conductor), hold serenely and defer gently if user is hovering the neural field
    const nextAfterConductor = getNextSlide(1);
    if (nextAfterConductor === null) return;
    cycleTimer = setTimeout(() => {
      if (document.hidden || !isBannerInView || (activeSlide === 1 && pointer.active)) {
        scheduleNextTransition();
        return;
      }
      transitionToSlide(nextAfterConductor);
    }, TIMING.conductorHoldMs);
  }

  function transitionToSlide(targetIndex) {
    if (isTransitioning || targetIndex === activeSlide) return;
    if (!enabledSlides.includes(targetIndex)) return;
    isTransitioning = true;
    if (cycleTimer) {
      clearTimeout(cycleTimer);
      cycleTimer = null;
    }

    if (targetIndex === 2 && slideRogue) {
      hydrateRogueMedia();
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

      if (slideStorm) {
        slideStorm.classList.toggle('is-active', activeSlide === 0);
        slideStorm.setAttribute('aria-hidden', activeSlide === 0 ? 'false' : 'true');
      }

      if (slideConductor) {
        slideConductor.classList.toggle('is-active', activeSlide === 1);
        slideConductor.setAttribute('aria-hidden', activeSlide === 1 ? 'false' : 'true');
      }

      if (slideRogue) {
        slideRogue.classList.toggle('is-active', activeSlide === 2);
        slideRogue.setAttribute('aria-hidden', activeSlide === 2 ? 'false' : 'true');
      }

      clearTransitionZoom(outgoingEl);
      primeTransitionEnterZoom(incomingEl);
      updateSlideIndicators(activeSlide);

      if (activeSlide === 1 && slideConductor) {
        stopStormQuoteAnimation();
        stopRogueSequence();
        resizeCanvas(true);
        reseedDynamicWalkers();
        triggerBatonGenesisCascade();
        ensureNeuralLoop();
      } else if (activeSlide === 2 && slideRogue) {
        stopStormQuoteAnimation();
        resetRogueSequence();
        resizeRogueCanvas();
      } else {
        stopStormQuoteAnimation();
        stopRogueSequence();
      }

      // Phase 3: Incoming banner smoothly zooms out to steady scale(1) as curtain reveals, then stays still
      setTimeout(() => {
        settleTransitionEnterZoom(incomingEl);
        curtain.classList.remove('is-blackout');
        curtain.classList.add('is-revealing');

        if (activeSlide === 0) {
          // Start full Storm & Qur'an quote animation cleanly from 0% right as Storm emerges!
          restartStormQuoteAnimation();
        } else if (activeSlide === 2 && slideRogue) {
          startRogueSequence();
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
    if (!canvas || !ctx || !slideConductor) return;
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
    if (!canvas || !ctx || !slideConductor || activeSlide !== 1 || !isBannerInView || document.hidden) {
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

  // ============================================================================
  // 3. SLIDE 2: 6MM FAST CUT-TO-CUT, ZOOM-IN/OUT, MASKED TEXT SWEEPS & FUSE ENGINE
  // ============================================================================
  const rCtx = rogueCanvas ? rogueCanvas.getContext('2d') : null;
  const rogueMontageStage = document.getElementById('rogue-montage-stage');
  const rogueCameraRig = document.getElementById('rogue-camera-rig');
  const rogueActs = slideRogue ? Array.from(slideRogue.querySelectorAll('.rogue-act')) : [];
  const rogueCutFlash = document.getElementById('rogue-cut-flash');
  const rogueKineticGroups = [
    slideRogue ? Array.from(slideRogue.querySelectorAll('[data-kinetic-sweep="0"]')) : [],
    slideRogue ? Array.from(slideRogue.querySelectorAll('[data-kinetic-sweep="1"]')) : []
  ];

  let rogueHydrated = false;
  let rogueW = 0;
  let rogueH = 0;
  let rogueDpr = 1;
  let rogueRafId = null;
  let rogueLastTs = 0;
  let rogueTime = 0;
  let rogueCurrentAct = 0;
  let rogueBeatBTriggered = false;
  let rogueIgnitionBursted = false;
  let rogueFinaleBursted = false;
  let rogueCrossDetonated = false;
  let rogueFinishQueued = false;
  let rogueClimaxIdx = -1;
  let rogueLastRunIdx = -1;
  let rogueJoltToggle = false;
  let rogueCamZoomToggle = false;
  let rogueRunSplines = [];
  let rogueCounterSpline = [];
  let rogueSparks = [];
  let rogueSmokes = [];
  let rogueStreaks = [];

  // Fast cut-to-cut choreography (~1.35s acts, 0.65s smash beat-B cuts, 0.26s strobe climax!)
  const ROGUE_ACTS = [
    { act: 1, start: 0.14, beatB: 0.80 },
    { act: 2, start: 1.48, beatB: 2.22 },
    { act: 3, start: 3.00, beatB: 3.76 },
    { act: 4, start: 4.58, beatB: 5.34 },
    { act: 5, start: 7.45, beatB: 8.05 }
  ];

  // Blistering 0.26s fast cut-to-cut climax strobe (6.15s -> 7.45s, 5 rapid smash cuts!)
  const ROGUE_CLIMAX_STROBE = [
    { t: 6.15, act: 1, beatB: true },
    { t: 6.41, act: 2, beatB: false },
    { t: 6.67, act: 3, beatB: true },
    { t: 6.93, act: 4, beatB: false },
    { t: 7.19, act: 4, beatB: true }
  ];

  // Two monumental left-to-right fast-moving blended & masked text sweeps across entire banner
  const ROGUE_KINETIC_SWEEPS = [
    { start: 1.35, end: 4.15 }, // Sweep 1: "PUTRAJAYA" racing left -> right out of banner
    { start: 4.40, end: 7.25 }  // Sweep 2: "MASJID BESI" racing left -> right out of banner
  ];

  // Multi-angle fast-crossing fuse runs synchronized with fast cut-to-cut acts
  const ROGUE_FUSE_RUNS = [
    { start: 0.14, end: 1.48, pts: [[-0.02, 0.78], [0.32, 0.52], [0.68, 0.42], [1.03, 0.20]] },
    { start: 1.48, end: 3.00, pts: [[1.03, 0.30], [0.66, 0.50], [0.32, 0.46], [-0.03, 0.68]] },
    { start: 3.00, end: 4.58, pts: [[-0.02, 0.22], [0.34, 0.44], [0.68, 0.56], [1.03, 0.78]] },
    { start: 4.58, end: 6.15, pts: [[1.03, 0.76], [0.66, 0.48], [0.30, 0.44], [-0.03, 0.24]] },
    { start: 6.15, end: 7.45, pts: [[-0.02, 0.62], [0.34, 0.50], [0.68, 0.46], [1.03, 0.34]], dualCross: true },
    { start: 7.45, end: 8.12, pts: [[-0.02, 0.46], [0.24, 0.50], [0.46, 0.48], [0.64, 0.50]], isFinale: true }
  ];

  const ROGUE_COUNTER_CROSS_PTS = [
    [1.03, 0.26], [0.66, 0.44], [0.32, 0.54], [-0.03, 0.72]
  ];

  function hydrateRogueMedia() {
    if (rogueHydrated || !slideRogue) return;
    rogueHydrated = true;
    const imgs = slideRogue.querySelectorAll('img[data-src]');
    imgs.forEach((img) => {
      const src = img.getAttribute('data-src');
      if (src) {
        img.setAttribute('src', src);
        img.removeAttribute('data-src');
      }
    });
  }

  function catmullRom(p0, p1, p2, p3, t) {
    const t2 = t * t;
    const t3 = t2 * t;
    return 0.5 * (
      (2 * p1) +
      (-p0 + p2) * t +
      (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 +
      (-p0 + 3 * p1 - 3 * p2 + p3) * t3
    );
  }

  function compileSplineFromNormPts(normPts, w, h, samples) {
    const ctrl = normPts.map(([nx, ny]) => ({ x: nx * w, y: ny * h }));
    const raw = [];
    const subSteps = 28;
    for (let i = 0; i < ctrl.length - 1; i++) {
      const p0 = ctrl[Math.max(0, i - 1)];
      const p1 = ctrl[i];
      const p2 = ctrl[i + 1];
      const p3 = ctrl[Math.min(ctrl.length - 1, i + 2)];
      for (let s = 0; s < subSteps; s++) {
        const t = s / subSteps;
        raw.push({
          x: catmullRom(p0.x, p1.x, p2.x, p3.x, t),
          y: catmullRom(p0.y, p1.y, p2.y, p3.y, t)
        });
      }
    }
    raw.push(ctrl[ctrl.length - 1]);

    const cumLen = [0];
    for (let i = 1; i < raw.length; i++) {
      const d = Math.hypot(raw[i].x - raw[i - 1].x, raw[i].y - raw[i - 1].y);
      cumLen.push(cumLen[i - 1] + d);
    }
    const totalLen = cumLen[cumLen.length - 1] || 1;
    const uniform = [];
    let j = 0;
    for (let k = 0; k <= samples; k++) {
      const target = (k / samples) * totalLen;
      while (j < cumLen.length - 2 && cumLen[j + 1] < target) j++;
      const segLen = Math.max(1e-4, cumLen[j + 1] - cumLen[j]);
      const frac = (target - cumLen[j]) / segLen;
      uniform.push({
        x: raw[j].x + (raw[j + 1].x - raw[j].x) * frac,
        y: raw[j].y + (raw[j + 1].y - raw[j].y) * frac
      });
    }
    return uniform;
  }

  function buildRogueSplines(w, h) {
    rogueRunSplines = ROGUE_FUSE_RUNS.map((run) => compileSplineFromNormPts(run.pts, w, h, 140));
    rogueCounterSpline = compileSplineFromNormPts(ROGUE_COUNTER_CROSS_PTS, w, h, 140);
  }

  function resizeRogueCanvas() {
    if (!rogueCanvas || !rCtx || !slideRogue) return;
    const rect = stage.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) return;
    rogueDpr = Math.min(window.devicePixelRatio || 1, 2);
    rogueW = Math.round(rect.width);
    rogueH = Math.round(rect.height);
    rogueCanvas.width = Math.round(rogueW * rogueDpr);
    rogueCanvas.height = Math.round(rogueH * rogueDpr);
    rCtx.setTransform(rogueDpr, 0, 0, rogueDpr, 0, 0);
    buildRogueSplines(rogueW, rogueH);
  }

  function triggerRogueJolt() {
    if (!rogueMontageStage) return;
    rogueJoltToggle = !rogueJoltToggle;
    const cls = rogueJoltToggle ? 'is-jolt-a' : 'is-jolt-b';
    rogueMontageStage.classList.remove('is-jolt-a', 'is-jolt-b');
    void rogueMontageStage.offsetWidth;
    rogueMontageStage.classList.add(cls);
    setTimeout(() => {
      rogueMontageStage.classList.remove('is-jolt-a', 'is-jolt-b');
    }, 95);
  }

  function spawnRogueSpeedStreaks(count, dirSign, anchorY) {
    if (rogueW <= 0) return;
    const n = count || 3;
    const sign = dirSign === -1 ? -1 : 1;
    for (let i = 0; i < n; i++) {
      const y = anchorY !== undefined
        ? anchorY + (Math.random() - 0.5) * rogueH * 0.42
        : rogueH * (0.14 + Math.random() * 0.72);
      const len = rogueW * (0.28 + Math.random() * 0.30);
      rogueStreaks.push({
        x: sign === 1 ? -len * (0.5 + i * 0.35) : rogueW + len * (0.2 + i * 0.35),
        y: Math.max(12, Math.min(rogueH - 12, y)),
        vx: sign * rogueW * (4.8 + Math.random() * 2.0),
        len: len,
        width: 1.4 + Math.random() * 1.8,
        life: 0,
        maxLife: 0.22 + Math.random() * 0.08
      });
    }
  }

  function triggerRogueCutFlash(withJolt, dirSign) {
    if (rogueCutFlash) {
      rogueCutFlash.classList.add('is-flashing');
      setTimeout(() => {
        rogueCutFlash.classList.remove('is-flashing');
      }, 60);
    }
    if (withJolt !== false) {
      triggerRogueJolt();
    }
    spawnRogueSpeedStreaks(3, dirSign || 1);
  }

  function spawnRogueSparks(x, y, count, boost, dirAngle) {
    const maxCap = prefersReducedMotion ? 110 : 480;
    for (let i = 0; i < count; i++) {
      if (rogueSparks.length >= maxCap) break;
      const isWildScatter = Math.random() < 0.28 || dirAngle === undefined;
      const spread = isWildScatter
        ? Math.random() * Math.PI * 2
        : dirAngle + (Math.random() - 0.5) * 1.55;
      const spd = (240 + Math.random() * 480) * boost;
      rogueSparks.push({
        x: x + (Math.random() - 0.5) * 5,
        y: y + (Math.random() - 0.5) * 5,
        vx: Math.cos(spread) * spd,
        vy: Math.sin(spread) * spd - (35 + Math.random() * 95) * boost,
        life: 0,
        maxLife: 0.24 + Math.random() * 0.44,
        size: 1.3 + Math.random() * 2.4,
        tier: Math.random()
      });
    }
  }

  function spawnRogueSmoke(x, y, dirAngle) {
    if (rogueSmokes.length > 38 || prefersReducedMotion) return;
    const back = dirAngle !== undefined ? dirAngle + Math.PI : Math.PI;
    rogueSmokes.push({
      x: x + (Math.random() - 0.5) * 6,
      y: y + (Math.random() - 0.5) * 4,
      vx: Math.cos(back) * (42 + Math.random() * 45),
      vy: Math.sin(back) * 28 - (24 + Math.random() * 28),
      r: 7 + Math.random() * 9,
      life: 0,
      maxLife: 0.65 + Math.random() * 0.55
    });
  }

  function triggerRogueCameraZoom(mode) {
    if (!rogueCameraRig) return;
    rogueCameraRig.classList.remove('is-cam-push', 'is-cam-pull', 'is-cam-finale');
    void rogueCameraRig.offsetWidth;
    if (mode === 'finale') {
      rogueCameraRig.classList.add('is-cam-finale');
    } else {
      rogueCamZoomToggle = !rogueCamZoomToggle;
      rogueCameraRig.classList.add(rogueCamZoomToggle ? 'is-cam-push' : 'is-cam-pull');
    }
  }

  function updateRogueKineticSweeps(nowSec) {
    if (!rogueW) return;
    for (let i = 0; i < ROGUE_KINETIC_SWEEPS.length; i++) {
      const group = rogueKineticGroups[i];
      if (!group || !group.length) continue;
      const sw = ROGUE_KINETIC_SWEEPS[i];
      if (nowSec < sw.start || nowSec > sw.end) {
        for (let g = 0; g < group.length; g++) {
          const el = group[g];
          if (el.style.opacity !== '0') {
            el.style.opacity = '0';
            el.style.transform = 'translate3d(-120%, -50%, 0) scale(0.95)';
          }
        }
        continue;
      }
      const p = (nowSec - sw.start) / (sw.end - sw.start);
      // Dynamic whip-cruise-exit curve: fast rocket in from left, crisp readable glide across center, fast shoot out right!
      const centered = p * 2 - 1; // -1 .. +1
      const eased = 0.5 + 0.5 * (0.62 * centered + 0.38 * centered * centered * centered);
      const elW = group[0].offsetWidth || rogueW * 0.78;
      const startX = -elW - rogueW * 0.08;
      const endX = rogueW * 1.08;
      const x = startX + (endX - startX) * eased;
      const sc = 0.94 + p * 0.14;
      const alpha = Math.min(1, p * 6.5, (1 - p) * 6.5) * 0.96;
      const opStr = alpha.toFixed(3);
      const tfStr = `translate3d(${x.toFixed(1)}px, -50%, 0) scale(${sc.toFixed(3)})`;
      for (let g = 0; g < group.length; g++) {
        group[g].style.opacity = opStr;
        group[g].style.transform = tfStr;
      }
    }
  }

  function setRogueAct(actNum, forceBeatB, camMode) {
    rogueCurrentAct = actNum;
    rogueBeatBTriggered = Boolean(forceBeatB);
    rogueActs.forEach((el) => {
      const n = Number(el.getAttribute('data-act'));
      el.classList.toggle('is-act-active', n === actNum);
      el.classList.toggle('is-beat-b', n === actNum && Boolean(forceBeatB));
    });
    if (actNum > 0) {
      triggerRogueCameraZoom(camMode || (actNum === 5 ? 'finale' : 'alternate'));
    }
  }

  function resetRogueSequence() {
    rogueTime = 0;
    rogueLastTs = 0;
    rogueCurrentAct = 0;
    rogueBeatBTriggered = false;
    rogueIgnitionBursted = false;
    rogueFinaleBursted = false;
    rogueCrossDetonated = false;
    rogueFinishQueued = false;
    rogueClimaxIdx = -1;
    rogueLastRunIdx = -1;
    rogueCamZoomToggle = false;
    rogueSparks = [];
    rogueSmokes = [];
    rogueStreaks = [];
    setRogueAct(0, false);
    if (rogueCameraRig) {
      rogueCameraRig.classList.remove('is-cam-push', 'is-cam-pull', 'is-cam-finale');
    }
    rogueKineticGroups.forEach((group) => {
      group.forEach((el) => {
        el.style.opacity = '0';
        el.style.transform = 'translate3d(-120%, -50%, 0) scale(0.95)';
      });
    });
    if (rCtx && rogueW > 0 && rogueH > 0) {
      rCtx.clearRect(0, 0, rogueW, rogueH);
    }
  }

  function stopRogueSequence() {
    if (rogueRafId !== null) {
      cancelAnimationFrame(rogueRafId);
      rogueRafId = null;
    }
  }

  function startRogueSequence() {
    if (!slideRogue || !rogueCanvas || !rCtx) return;
    hydrateRogueMedia();
    resizeRogueCanvas();
    resetRogueSequence();
    ensureRogueLoop();
  }

  function ensureRogueLoop() {
    if (rogueRafId === null && activeSlide === 2 && slideRogue && isBannerInView && !document.hidden) {
      rogueLastTs = 0;
      rogueRafId = requestAnimationFrame(drawRogueFuseFrame);
    }
  }

  function sampleSplineAt(spline, prog) {
    if (!spline || !spline.length) return { x: 0, y: 0, idx: 0, angle: 0 };
    const clamped = Math.max(0, Math.min(1, prog));
    const exact = clamped * (spline.length - 1);
    const idx = Math.min(spline.length - 2, Math.floor(exact));
    const f = exact - idx;
    const pA = spline[idx];
    const pB = spline[idx + 1];
    return {
      x: pA.x + (pB.x - pA.x) * f,
      y: pA.y + (pB.y - pA.y) * f,
      idx: idx,
      angle: Math.atan2(pB.y - pA.y, pB.x - pA.x)
    };
  }

  function drawSingleBurningFuse(spline, prog, isBurst, fadeAlpha) {
    if (!spline || spline.length < 2 || fadeAlpha <= 0.01) return null;
    const tip = sampleSplineAt(spline, prog);

    // 1. Sleek unburned taut braided cord ahead of blazing spark tip
    if (prog < 0.992) {
      rCtx.save();
      rCtx.globalAlpha = fadeAlpha;
      rCtx.beginPath();
      rCtx.moveTo(tip.x, tip.y);
      for (let i = tip.idx + 1; i < spline.length; i++) {
        rCtx.lineTo(spline[i].x, spline[i].y);
      }
      rCtx.strokeStyle = 'rgba(0, 4, 10, 0.85)';
      rCtx.lineWidth = 5.4;
      rCtx.lineCap = 'round';
      rCtx.stroke();

      rCtx.strokeStyle = 'rgba(202, 162, 78, 0.78)';
      rCtx.lineWidth = 2.4;
      rCtx.stroke();

      rCtx.setLineDash([4, 4]);
      rCtx.strokeStyle = 'rgba(254, 240, 178, 0.62)';
      rCtx.lineWidth = 1.1;
      rCtx.stroke();
      rCtx.restore();
    }

    // 2. Blazing molten incandescent wake stretching fast behind the racing tip
    if (prog > 0.008) {
      const wakeSamples = 34;
      const startIdx = Math.max(0, tip.idx - wakeSamples);
      rCtx.save();
      rCtx.globalCompositeOperation = 'lighter';
      rCtx.globalAlpha = fadeAlpha;
      const wakeGrad = rCtx.createLinearGradient(
        spline[startIdx].x, spline[startIdx].y, tip.x, tip.y
      );
      wakeGrad.addColorStop(0, 'rgba(220, 38, 38, 0)');
      wakeGrad.addColorStop(0.35, 'rgba(234, 88, 12, 0.62)');
      wakeGrad.addColorStop(0.76, 'rgba(251, 191, 36, 0.92)');
      wakeGrad.addColorStop(1, 'rgba(255, 254, 244, 1)');
      rCtx.beginPath();
      rCtx.moveTo(spline[startIdx].x, spline[startIdx].y);
      for (let i = startIdx + 1; i <= tip.idx; i++) {
        rCtx.lineTo(spline[i].x, spline[i].y);
      }
      rCtx.lineTo(tip.x, tip.y);
      rCtx.strokeStyle = wakeGrad;
      rCtx.lineWidth = 5.2;
      rCtx.lineCap = 'round';
      rCtx.stroke();

      // Inner white-hot plasma core along final 10 samples
      const hotStart = Math.max(0, tip.idx - 10);
      rCtx.beginPath();
      rCtx.moveTo(spline[hotStart].x, spline[hotStart].y);
      for (let i = hotStart + 1; i <= tip.idx; i++) {
        rCtx.lineTo(spline[i].x, spline[i].y);
      }
      rCtx.lineTo(tip.x, tip.y);
      rCtx.strokeStyle = 'rgba(255, 255, 248, 0.92)';
      rCtx.lineWidth = 2.0;
      rCtx.stroke();
      rCtx.restore();
    }

    // 3. Roaring incandescent spark head + wide cinema anamorphic star flare
    const flicker = 0.86 + Math.sin(rogueTime * 96) * 0.12 + Math.random() * 0.18;
    const outerR = (isBurst ? 92 : 56) * flicker;
    rCtx.save();
    rCtx.globalCompositeOperation = 'lighter';
    rCtx.globalAlpha = fadeAlpha;
    const glow = rCtx.createRadialGradient(tip.x, tip.y, 0, tip.x, tip.y, outerR);
    glow.addColorStop(0, 'rgba(255, 255, 250, 1)');
    glow.addColorStop(0.16, 'rgba(254, 240, 138, 0.96)');
    glow.addColorStop(0.42, 'rgba(249, 115, 22, 0.56)');
    glow.addColorStop(0.74, 'rgba(220, 38, 38, 0.20)');
    glow.addColorStop(1, 'rgba(220, 38, 38, 0)');
    rCtx.beginPath();
    rCtx.arc(tip.x, tip.y, outerR, 0, Math.PI * 2);
    rCtx.fillStyle = glow;
    rCtx.fill();

    // Razor-wide horizontal anamorphic lens flare
    const flareW = (isBurst ? 145 : 92) * flicker;
    const hGrad = rCtx.createLinearGradient(tip.x - flareW, tip.y, tip.x + flareW, tip.y);
    hGrad.addColorStop(0, 'rgba(254, 243, 199, 0)');
    hGrad.addColorStop(0.5, 'rgba(255, 255, 246, 0.98)');
    hGrad.addColorStop(1, 'rgba(254, 243, 199, 0)');
    rCtx.strokeStyle = hGrad;
    rCtx.lineWidth = isBurst ? 3.2 : 2.3;
    rCtx.beginPath();
    rCtx.moveTo(tip.x - flareW, tip.y);
    rCtx.lineTo(tip.x + flareW, tip.y);
    rCtx.stroke();

    // Subtle crisp cross-glint aligned perpendicular/diagonal to fuse velocity
    const glintLen = (isBurst ? 44 : 26) * flicker;
    const gA = tip.angle + Math.PI * 0.35;
    const gx = Math.cos(gA) * glintLen;
    const gy = Math.sin(gA) * glintLen;
    const cGrad = rCtx.createLinearGradient(tip.x - gx, tip.y - gy, tip.x + gx, tip.y + gy);
    cGrad.addColorStop(0, 'rgba(254, 243, 199, 0)');
    cGrad.addColorStop(0.5, 'rgba(255, 250, 224, 0.78)');
    cGrad.addColorStop(1, 'rgba(254, 243, 199, 0)');
    rCtx.strokeStyle = cGrad;
    rCtx.lineWidth = 1.6;
    rCtx.beginPath();
    rCtx.moveTo(tip.x - gx, tip.y - gy);
    rCtx.lineTo(tip.x + gx, tip.y + gy);
    rCtx.stroke();

    rCtx.beginPath();
    rCtx.arc(tip.x, tip.y, (isBurst ? 6.2 : 4.8) * flicker, 0, Math.PI * 2);
    rCtx.fillStyle = '#ffffff';
    rCtx.fill();
    rCtx.restore();

    return tip;
  }

  function drawRogueFuseFrame(ts) {
    if (activeSlide !== 2 || !isBannerInView || document.hidden || !rCtx) {
      rogueRafId = null;
      return;
    }
    if (!rogueLastTs) rogueLastTs = ts;
    const dt = Math.min(0.05, Math.max(0.001, (ts - rogueLastTs) / 1000));
    rogueLastTs = ts;
    rogueTime += dt;

    if (rogueW <= 0 || rogueH <= 0 || !rogueRunSplines.length) {
      resizeRogueCanvas();
    }

    // Determine active fast-crossing fuse run
    let activeRunIdx = -1;
    let runProg = 0;
    for (let i = 0; i < ROGUE_FUSE_RUNS.length; i++) {
      const r = ROGUE_FUSE_RUNS[i];
      if (rogueTime >= r.start && rogueTime <= r.end) {
        activeRunIdx = i;
        const lin = Math.max(0, Math.min(1, (rogueTime - r.start) / (r.end - r.start)));
        // Whip-acceleration easing: rockets off the mark and slices fast across the middle!
        runProg = Math.min(1, lin * 0.78 + Math.pow(lin, 1.35) * 0.22);
        break;
      }
    }

    const activeRun = activeRunIdx >= 0 ? ROGUE_FUSE_RUNS[activeRunIdx] : null;
    const activeSpline = activeRunIdx >= 0 ? rogueRunSplines[activeRunIdx] : null;
    const activeTip = activeSpline ? sampleSplineAt(activeSpline, runProg) : null;
    const dirSign = activeTip ? (Math.cos(activeTip.angle) >= 0 ? 1 : -1) : 1;

    // 1. Match-Strike Ignition burst on sequence entry
    if (!rogueIgnitionBursted && rogueTime >= 0.12) {
      rogueIgnitionBursted = true;
      const p0 = rogueRunSplines[0] && rogueRunSplines[0][0];
      if (p0) spawnRogueSparks(p0.x + 28, p0.y, 95, 1.55);
      triggerRogueCutFlash(true, 1);
    }

    // Fresh high-speed directional burst each time a new Act fuse run whips in!
    if (activeRunIdx >= 0 && activeRunIdx !== rogueLastRunIdx) {
      rogueLastRunIdx = activeRunIdx;
      if (activeTip) {
        spawnRogueSparks(activeTip.x, activeTip.y, 46, 1.35, activeTip.angle + Math.PI);
        spawnRogueSpeedStreaks(4, dirSign, activeTip.y);
      }
    }

    // 2. Rapid-Fire Cut-to-Cut Climax Strobe (6.15s -> 7.45s) OR Fast 5-Act Choreography
    if (rogueTime >= 6.15 && rogueTime < 7.45) {
      for (let c = ROGUE_CLIMAX_STROBE.length - 1; c >= 0; c--) {
        if (rogueTime >= ROGUE_CLIMAX_STROBE[c].t) {
          if (rogueClimaxIdx !== c) {
            rogueClimaxIdx = c;
            const st = ROGUE_CLIMAX_STROBE[c];
            setRogueAct(st.act, st.beatB, 'alternate');
            triggerRogueCutFlash(true, c % 2 === 0 ? 1 : -1);
            if (activeTip) {
              spawnRogueSparks(activeTip.x, activeTip.y, 52, 1.45, activeTip.angle + Math.PI);
            }
          }
          break;
        }
      }
      // Mid-air X-Cross collision burst when main & counter fuses intersect dead-center!
      if (!rogueCrossDetonated && runProg >= 0.48) {
        rogueCrossDetonated = true;
        spawnRogueSparks(rogueW * 0.50, rogueH * 0.49, 115, 1.68);
        triggerRogueCutFlash(true, 1);
        spawnRogueSpeedStreaks(5, 1, rogueH * 0.49);
        spawnRogueSpeedStreaks(4, -1, rogueH * 0.49);
      }
    } else {
      for (let i = ROGUE_ACTS.length - 1; i >= 0; i--) {
        const spec = ROGUE_ACTS[i];
        if (rogueTime >= spec.start) {
          if (rogueCurrentAct !== spec.act) {
            setRogueAct(spec.act, false, spec.act === 5 ? 'finale' : 'alternate');
            triggerRogueCutFlash(true, dirSign);
            if (activeTip) {
              spawnRogueSparks(activeTip.x, activeTip.y, 56, 1.42, activeTip.angle + Math.PI);
            }
          }
          if (!rogueBeatBTriggered && rogueTime >= spec.beatB) {
            rogueBeatBTriggered = true;
            const actEl = rogueActs.find((el) => Number(el.getAttribute('data-act')) === spec.act);
            if (actEl) actEl.classList.add('is-beat-b');
            triggerRogueCameraZoom(spec.act === 5 ? 'finale' : 'alternate');
            triggerRogueCutFlash(true, dirSign);
            if (activeTip) {
              spawnRogueSparks(activeTip.x, activeTip.y, 46, 1.30, activeTip.angle + Math.PI);
            }
          }
          break;
        }
      }
    }

    // 2b. Sync monumental left-to-right blended & full-banner masked kinetic display sweeps
    updateRogueKineticSweeps(rogueTime);

    // 3. Roaring framerate-independent conical pyrotechnic spark jet-spray!
    const frameScale = Math.max(1, Math.min(3, Math.round(dt * 60)));
    if (activeTip && activeRun) {
      const perFrame = prefersReducedMotion ? 4 : 13;
      spawnRogueSparks(activeTip.x, activeTip.y, perFrame * frameScale, 1.15, activeTip.angle + Math.PI);
      if (Math.random() < 0.72) {
        spawnRogueSmoke(activeTip.x, activeTip.y, activeTip.angle);
      }
      if (activeRun.dualCross && rogueCounterSpline.length) {
        const cTip = sampleSplineAt(rogueCounterSpline, runProg);
        spawnRogueSparks(cTip.x, cTip.y, Math.round(perFrame * 0.75) * frameScale, 1.15, cTip.angle + Math.PI);
      }
    }

    // 4. Explosive Hero Finale Detonation when Act 5 fuse reaches center-right convergence (8.12s)
    if (!rogueFinaleBursted && rogueTime >= 8.12) {
      rogueFinaleBursted = true;
      const finSpline = rogueRunSplines[rogueRunSplines.length - 1];
      const finEnd = finSpline ? finSpline[finSpline.length - 1] : { x: rogueW * 0.64, y: rogueH * 0.50 };
      spawnRogueSparks(finEnd.x, finEnd.y, 140, 1.85);
      triggerRogueCutFlash(true, 1);
      spawnRogueSpeedStreaks(6, 1, finEnd.y);
      spawnRogueSpeedStreaks(4, -1, finEnd.y);
    }

    // 5. Transition smoothly to next enabled banner (or cleanly replay if Putrajaya is the only active banner)
    if (!rogueFinishQueued && rogueTime >= TIMING.rogueSequenceSec && !isTransitioning) {
      rogueFinishQueued = true;
      const nextAfterRogue = getNextSlide(2);
      if (nextAfterRogue !== null) {
        transitionToSlide(nextAfterRogue);
      } else {
        setTimeout(() => {
          if (activeSlide === 2 && slideRogue && !document.hidden) {
            startRogueSequence();
          }
        }, 450);
      }
    }

    // 6. Render Canvas: Speed Streaks -> Smoke -> Fast-Cross Burning Fuse(s) -> Ballistic Jet Sparks
    rCtx.clearRect(0, 0, rogueW, rogueH);

    // 6a. High-speed directional anamorphic light-streaks slicing across cuts
    rCtx.save();
    rCtx.globalCompositeOperation = 'lighter';
    for (let i = rogueStreaks.length - 1; i >= 0; i--) {
      const st = rogueStreaks[i];
      st.life += dt;
      if (st.life >= st.maxLife) {
        rogueStreaks.splice(i, 1);
        continue;
      }
      st.x += st.vx * dt;
      const a = Math.sin((st.life / st.maxLife) * Math.PI) * 0.68;
      const lg = rCtx.createLinearGradient(st.x, st.y, st.x + st.len, st.y);
      lg.addColorStop(0, 'rgba(251, 191, 36, 0)');
      lg.addColorStop(0.52, `rgba(255, 250, 224, ${a.toFixed(3)})`);
      lg.addColorStop(1, 'rgba(234, 88, 12, 0)');
      rCtx.strokeStyle = lg;
      rCtx.lineWidth = st.width;
      rCtx.beginPath();
      rCtx.moveTo(st.x, st.y);
      rCtx.lineTo(st.x + st.len, st.y);
      rCtx.stroke();
    }
    rCtx.restore();

    // 6b. Fast-drifting smoke wisps behind the scorching tip
    for (let i = rogueSmokes.length - 1; i >= 0; i--) {
      const sm = rogueSmokes[i];
      sm.life += dt;
      if (sm.life >= sm.maxLife) {
        rogueSmokes.splice(i, 1);
        continue;
      }
      sm.x += sm.vx * dt;
      sm.y += sm.vy * dt;
      sm.r += 22 * dt;
      const p = sm.life / sm.maxLife;
      const a = Math.sin(p * Math.PI) * 0.16;
      const sg = rCtx.createRadialGradient(sm.x, sm.y, 0, sm.x, sm.y, sm.r);
      sg.addColorStop(0, `rgba(148, 163, 184, ${a.toFixed(3)})`);
      sg.addColorStop(1, 'rgba(15, 23, 42, 0)');
      rCtx.beginPath();
      rCtx.arc(sm.x, sm.y, sm.r, 0, Math.PI * 2);
      rCtx.fillStyle = sg;
      rCtx.fill();
    }

    // 6c. Draw Active Fast-Crossing Burning Fuse (plus counter-fuse X-cross during climax strobe!)
    if (activeSpline && activeRun) {
      const isHotBurst = runProg < 0.08 || runProg > 0.92 || Boolean(activeRun.dualCross) || Boolean(activeRun.isFinale);
      drawSingleBurningFuse(activeSpline, runProg, isHotBurst, 1.0);
      if (activeRun.dualCross && rogueCounterSpline.length) {
        drawSingleBurningFuse(rogueCounterSpline, runProg, true, 0.95);
      }
    } else if (rogueTime > 8.12 && rogueTime < 8.48) {
      // Brief afterglow flash right at the detonation point before fading out cleanly
      const finSpline = rogueRunSplines[rogueRunSplines.length - 1];
      const fade = Math.max(0, 1 - (rogueTime - 8.12) / 0.36);
      if (finSpline) drawSingleBurningFuse(finSpline, 1.0, true, fade);
    }

    // 6d. High-velocity ballistic molten sparks with razor-sharp velocity-vector streaks!
    rCtx.save();
    rCtx.globalCompositeOperation = 'lighter';
    for (let i = rogueSparks.length - 1; i >= 0; i--) {
      const sp = rogueSparks[i];
      sp.life += dt;
      if (sp.life >= sp.maxLife) {
        rogueSparks.splice(i, 1);
        continue;
      }
      sp.vx *= Math.pow(0.968, dt * 60);
      sp.vy += 340 * dt;
      sp.x += sp.vx * dt;
      sp.y += sp.vy * dt;

      // Velocity-vector motion blur tail (~38ms shutter exposure so streaks ALWAYS look blazingly fast!)
      const tailX = sp.x - sp.vx * 0.038;
      const tailY = sp.y - sp.vy * 0.038;
      const t = sp.life / sp.maxLife;
      const alpha = Math.min(1, (1 - t) * 1.15);

      rCtx.beginPath();
      rCtx.moveTo(tailX, tailY);
      rCtx.lineTo(sp.x, sp.y);
      if (sp.tier > 0.62) {
        rCtx.strokeStyle = `rgba(255, 253, 230, ${alpha.toFixed(3)})`;
      } else if (sp.tier > 0.34) {
        rCtx.strokeStyle = `rgba(253, 224, 71, ${alpha.toFixed(3)})`;
      } else if (sp.tier > 0.14) {
        rCtx.strokeStyle = `rgba(249, 115, 22, ${alpha.toFixed(3)})`;
      } else {
        rCtx.strokeStyle = `rgba(239, 68, 68, ${(alpha * 0.88).toFixed(3)})`;
      }
      rCtx.lineWidth = Math.max(1.0, sp.size * (1 - t * 0.40));
      rCtx.lineCap = 'round';
      rCtx.stroke();
    }
    rCtx.restore();

    rogueRafId = requestAnimationFrame(drawRogueFuseFrame);
  }

  function ensureNeuralLoop() {
    if (rafId === null && canvas && ctx && slideConductor && activeSlide === 1 && isBannerInView && !document.hidden) {
      lastTimestamp = 0;
      rafId = requestAnimationFrame(drawNeuralFrame);
    }
  }

  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        isBannerInView = entries[0].isIntersecting;
        if (isBannerInView) {
          if (activeSlide === 1) ensureNeuralLoop();
          if (activeSlide === 2) ensureRogueLoop();
        }
      },
      { threshold: 0.02 }
    );
    observer.observe(stage);
  }

  document.addEventListener('visibilitychange', () => {
    if (!document.hidden && isBannerInView) {
      if (activeSlide === 1) ensureNeuralLoop();
      if (activeSlide === 2) ensureRogueLoop();
    }
  });

  let resizeTimer = null;
  window.addEventListener(
    'resize',
    () => {
      if (resizeTimer) clearTimeout(resizeTimer);
      resizeTimer = setTimeout(() => {
        resizeCanvas(true);
        resizeRogueCanvas();
      }, 140);
    },
    { passive: true }
  );

  // Initialize cleanly based on initial CMS-enabled active slide
  resizeCanvas(true);
  resizeRogueCanvas();
  updateSlideIndicators(activeSlide);
  if (activeSlide === 1 && slideConductor) {
    stopStormQuoteAnimation();
    stopRogueSequence();
    triggerBatonGenesisCascade();
    ensureNeuralLoop();
  } else if (activeSlide === 2 && slideRogue) {
    stopStormQuoteAnimation();
    startRogueSequence();
  } else if (activeSlide === 0 && slideStorm) {
    stopRogueSequence();
    restartStormQuoteAnimation();
  }
  scheduleNextTransition();
})();
