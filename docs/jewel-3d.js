import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const REDUCED_MOTION = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const MODELS = window.KIFFEURS_MODELS || [];
if (!MODELS.length) {
  console.warn('[Kiffeurs 3D] No model manifest found.');
}

const bySlug = new Map(MODELS.map((m) => [m.slug, m]));
const glbCache = new Map();
const loader = new GLTFLoader();

function upgradeMaterials(root) {
  root.traverse((node) => {
    if (!node.isMesh) return;
    const oldMat = node.material;
    const name = (oldMat && oldMat.name ? oldMat.name : '').toLowerCase();

    let mat;
    if (name.includes('or')) {
      mat = new THREE.MeshPhysicalMaterial({
        color: new THREE.Color('#ebb957'),
        metalness: 1.0,
        roughness: 0.16,
        clearcoat: 0.35,
        clearcoatRoughness: 0.12,
        envMapIntensity: 1.75
      });
    } else if (name.includes('argent')) {
      mat = new THREE.MeshPhysicalMaterial({
        color: new THREE.Color('#e3e6ed'),
        metalness: 1.0,
        roughness: 0.14,
        clearcoat: 0.4,
        clearcoatRoughness: 0.1,
        envMapIntensity: 1.8
      });
    } else if (name.includes('noir')) {
      mat = new THREE.MeshPhysicalMaterial({
        color: new THREE.Color('#191b22'),
        metalness: 0.88,
        roughness: 0.24,
        clearcoat: 0.55,
        clearcoatRoughness: 0.15,
        envMapIntensity: 1.5
      });
    } else if (name.includes('rubis')) {
      mat = new THREE.MeshPhysicalMaterial({
        color: new THREE.Color('#c81128'),
        emissive: new THREE.Color('#3a020a'),
        emissiveIntensity: 0.35,
        metalness: 0.08,
        roughness: 0.04,
        clearcoat: 1.0,
        clearcoatRoughness: 0.02,
        reflectivity: 1.0,
        ior: 1.77,
        envMapIntensity: 2.2
      });
    } else if (name.includes('fuchsia')) {
      mat = new THREE.MeshPhysicalMaterial({
        color: new THREE.Color('#d81b68'),
        emissive: new THREE.Color('#36021a'),
        emissiveIntensity: 0.3,
        metalness: 0.08,
        roughness: 0.05,
        clearcoat: 1.0,
        clearcoatRoughness: 0.02,
        ior: 1.72,
        envMapIntensity: 2.1
      });
    } else if (name.includes('glace')) {
      mat = new THREE.MeshPhysicalMaterial({
        color: new THREE.Color('#eaf6ff'),
        metalness: 0.15,
        roughness: 0.02,
        clearcoat: 1.0,
        clearcoatRoughness: 0.01,
        reflectivity: 1.0,
        ior: 2.4,
        envMapIntensity: 2.5
      });
    } else if (name.includes('perle')) {
      mat = new THREE.MeshPhysicalMaterial({
        color: new THREE.Color('#f4ede3'),
        metalness: 0.12,
        roughness: 0.18,
        clearcoat: 0.85,
        clearcoatRoughness: 0.12,
        iridescence: 0.45,
        iridescenceIOR: 1.35,
        envMapIntensity: 1.4
      });
    } else {
      mat = oldMat;
    }
    node.material = mat;
    node.castShadow = false;
    node.receiveShadow = false;
  });
}

function loadGlb(slug) {
  const entry = bySlug.get(slug);
  if (!entry) return Promise.reject(new Error('Unknown slug: ' + slug));
  if (glbCache.has(slug)) {
    return Promise.resolve(glbCache.get(slug).clone(true));
  }
  return new Promise((resolve, reject) => {
    loader.load(
      entry.glb,
      (gltf) => {
        const scene = gltf.scene;
        upgradeMaterials(scene);
        // Orient ring/anklet at an iconic sculpted three-quarter angle
        const isAnklet = entry.zone === 'cheville';
        scene.rotation.x = isAnklet ? 0.42 : 0.48;
        scene.rotation.z = isAnklet ? -0.1 : -0.14;
        glbCache.set(slug, scene);
        resolve(scene.clone(true));
      },
      undefined,
      (err) => reject(err)
    );
  });
}

class JewelStage {
  constructor(container, options = {}) {
    this.container = container;
    this.options = Object.assign({
      enableZoom: false,
      cameraZ: 3.15,
      autoRotateSpeed: 0.46,
      floatAmp: 0.045,
      exposure: 1.24,
      darkMode: false,
      onFirstReady: null
    }, options);

    this.visible = true;
    this.autoRotate = !REDUCED_MOTION;
    this.userInteracting = false;
    this.resumeTimer = null;
    this.currentGroup = null;
    this.swapProgress = 1;
    this.currentSlug = null;
    this.readyFired = false;
    this.clock = new THREE.Clock();

    this.init();
  }

  init() {
    const w = Math.max(200, this.container.clientWidth);
    const h = Math.max(200, this.container.clientHeight);

    this.renderer = new THREE.WebGLRenderer({
      antialias: true,
      alpha: true,
      powerPreference: 'high-performance'
    });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    this.renderer.setSize(w, h);
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = this.options.exposure;
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.renderer.domElement.className = 'three-canvas';
    this.container.appendChild(this.renderer.domElement);

    this.scene = new THREE.Scene();

    // High-jewellery studio reflections via RoomEnvironment PMREM
    const pmrem = new THREE.PMREMGenerator(this.renderer);
    const envTex = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
    this.scene.environment = envTex;
    pmrem.dispose();

    this.camera = new THREE.PerspectiveCamera(34, w / h, 0.1, 50);
    this.camera.position.set(0, 0.32, this.options.cameraZ);

    // Three-point luxury jewellery light rig
    const keyLight = new THREE.DirectionalLight(0xfce4a8, this.options.darkMode ? 2.4 : 2.1);
    keyLight.position.set(3.5, 4.5, 4.2);
    this.scene.add(keyLight);

    const rimLight = new THREE.DirectionalLight(0xe2ecff, this.options.darkMode ? 1.8 : 1.3);
    rimLight.position.set(-4.0, 2.2, -3.5);
    this.scene.add(rimLight);

    const crimsonBounce = new THREE.PointLight(0xe0245e, this.options.darkMode ? 1.4 : 0.75, 10);
    crimsonBounce.position.set(1.2, -2.4, 2.0);
    this.scene.add(crimsonBounce);

    const warmTop = new THREE.HemisphereLight(0xfff7e8, this.options.darkMode ? 0x16121a : 0xd9cfc4, 0.65);
    this.scene.add(warmTop);

    this.pivot = new THREE.Group();
    this.scene.add(this.pivot);

    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.enableDamping = true;
    this.controls.dampingFactor = 0.06;
    this.controls.enablePan = false;
    this.controls.enableZoom = this.options.enableZoom;
    this.controls.minDistance = 2.0;
    this.controls.maxDistance = 5.4;
    this.controls.rotateSpeed = 0.72;

    this.controls.addEventListener('start', () => {
      this.userInteracting = true;
      if (this.resumeTimer) clearTimeout(this.resumeTimer);
    });
    this.controls.addEventListener('end', () => {
      this.resumeTimer = setTimeout(() => {
        this.userInteracting = false;
      }, 3200);
    });

    // Resize observer
    this.ro = new ResizeObserver(() => {
      const nw = Math.max(120, this.container.clientWidth);
      const nh = Math.max(120, this.container.clientHeight);
      this.camera.aspect = nw / nh;
      this.camera.updateProjectionMatrix();
      this.renderer.setSize(nw, nh);
    });
    this.ro.observe(this.container);

    // Pause render loop when offscreen
    this.io = new IntersectionObserver((entries) => {
      this.visible = entries[0].isIntersecting;
    }, { threshold: 0.05 });
    this.io.observe(this.container);

    this.animate();
  }

  async show(slug) {
    if (this.currentSlug === slug) return;
    this.currentSlug = slug;
    const token = slug;
    try {
      const mesh = await loadGlb(slug);
      if (this.currentSlug !== token) return;

      if (this.currentGroup) {
        this.pivot.remove(this.currentGroup);
      }
      this.currentGroup = mesh;
      this.pivot.add(this.currentGroup);
      this.swapProgress = REDUCED_MOTION ? 1 : 0.01;
      this.pivot.scale.setScalar(REDUCED_MOTION ? 1 : 0.78);

      if (!this.readyFired) {
        this.readyFired = true;
        this.container.classList.add('is-3d-ready');
        if (this.options.onFirstReady) this.options.onFirstReady();
      }
    } catch (err) {
      console.warn('[Kiffeurs 3D] Load failed for', slug, err);
    }
  }

  resetView() {
    this.camera.position.set(0, 0.32, this.options.cameraZ);
    this.controls.target.set(0, 0, 0);
    this.controls.update();
    this.pivot.rotation.set(0, 0, 0);
  }

  setAutoRotate(on) {
    this.autoRotate = Boolean(on) && !REDUCED_MOTION;
  }

  animate() {
    requestAnimationFrame(() => this.animate());
    if (!this.visible) return;

    const dt = Math.min(this.clock.getDelta(), 0.05);
    const elapsed = this.clock.elapsedTime;

    if (this.currentGroup) {
      if (this.swapProgress < 1) {
        this.swapProgress = Math.min(1, this.swapProgress + dt * 3.8);
        const ease = 1 - Math.pow(1 - this.swapProgress, 3);
        this.pivot.scale.setScalar(0.78 + 0.22 * ease);
      }

      if (this.autoRotate && !this.userInteracting) {
        this.pivot.rotation.y += dt * this.options.autoRotateSpeed;
      }

      if (!REDUCED_MOTION && this.options.floatAmp > 0) {
        this.pivot.position.y = Math.sin(elapsed * 1.45) * this.options.floatAmp;
      }
    }

    this.controls.update();
    this.renderer.render(this.scene, this.camera);
  }
}

// ==========================================================================
// Bootstrap Hero 3D Stage + Dark Velvet 29-Jewel Vault
// ==========================================================================

function getLang() {
  return document.documentElement.lang === 'en' ? 'en' : 'fr';
}

const ZONE_LABELS = {
  fr: { gros: 'Gros orteil', '2e': '2e orteil', '3e': '3e orteil', cheville: 'Cheville' },
  en: { gros: 'Big toe', '2e': '2nd toe', '3e': '3rd toe', cheville: 'Ankle' }
};

const MAT_LABELS = {
  fr: { or: 'Or 18k', argent: 'Argent', noir: 'Métal noir', rubis: 'Rubis', glace: 'Diamant', fuchsia: 'Fuchsia', perle: 'Perle' },
  en: { or: '18k Gold', argent: 'Silver', noir: 'Black Metal', rubis: 'Ruby', glace: 'Ice Diamond', fuchsia: 'Fuchsia', perle: 'Pearl' }
};

function initShowrooms() {
  if (!MODELS.length) return;

  // 1. Hero 3D Stage
  const heroBox = document.getElementById('hero3dStage');
  const heroBtns = document.querySelectorAll('[data-hero-model]');
  const heroCaption = document.getElementById('hero3dCaption');

  if (heroBox) {
    let heroStage = null;
    try {
      heroStage = new JewelStage(heroBox, {
        enableZoom: false,
        cameraZ: 3.0,
        autoRotateSpeed: 0.45,
        floatAmp: 0.045,
        exposure: 1.28,
        darkMode: false
      });
      heroStage.show('couronne');
    } catch (e) {
      console.warn('[Kiffeurs 3D] Hero WebGL unavailable, keeping fallback image.', e);
    }

    function updateHeroCaption(slug) {
      const m = bySlug.get(slug);
      if (!m || !heroCaption) return;
      const lang = getLang();
      const name = (m[lang] || m.fr).toUpperCase();
      const zone = (ZONE_LABELS[lang][m.zone] || m.zone).toUpperCase();
      heroCaption.textContent = lang === 'fr'
        ? `3D TEMPS RÉEL · ${name} (${zone}) · GLISSER POUR TOURNER`
        : `LIVE 3D · ${name} (${zone}) · DRAG TO ROTATE`;
    }

    heroBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        const slug = btn.dataset.heroModel;
        heroBtns.forEach((b) => b.setAttribute('aria-pressed', b.dataset.heroModel === slug ? 'true' : 'false'));
        if (heroStage) heroStage.show(slug);
        updateHeroCaption(slug);
      });
    });

    window.addEventListener('kiffeurs:lang', () => {
      const active = document.querySelector('[data-hero-model][aria-pressed="true"]');
      if (active) updateHeroCaption(active.dataset.heroModel);
    });
  }

  // 2. Dark Velvet 29-Jewel Vault
  const vaultBox = document.getElementById('vault3dStage');
  const vaultList = document.getElementById('vaultList');
  const vaultTitle = document.getElementById('vaultTitle');
  const vaultQuote = document.getElementById('vaultQuote');
  const vaultSpecs = document.getElementById('vaultSpecs');
  const vaultSpinBtn = document.getElementById('vaultSpinBtn');
  const vaultResetBtn = document.getElementById('vaultResetBtn');

  if (vaultBox && vaultList) {
    let vaultStage = null;
    let activeVaultSlug = 'serpent';
    let spinning = !REDUCED_MOTION;

    try {
      vaultStage = new JewelStage(vaultBox, {
        enableZoom: true,
        cameraZ: 3.45,
        autoRotateSpeed: 0.42,
        floatAmp: 0.03,
        exposure: 1.32,
        darkMode: true
      });
    } catch (e) {
      console.warn('[Kiffeurs 3D] Vault WebGL unavailable.', e);
    }

    function renderVaultInfo(slug) {
      const m = bySlug.get(slug);
      if (!m) return;
      const lang = getLang();
      if (vaultTitle) vaultTitle.textContent = m[lang] || m.fr;
      if (vaultQuote) {
        const q = lang === 'fr' ? m.mfr : m.men;
        vaultQuote.textContent = q ? (lang === 'fr' ? `« ${q} »` : `“${q}”`) : '';
      }
      if (vaultSpecs) {
        const zone = ZONE_LABELS[lang][m.zone] || m.zone;
        const mats = m.mats.map((x) => MAT_LABELS[lang][x] || x).join(' · ');
        const dims = `${m.mm[0]} × ${m.mm[1]} × ${m.mm[2]} mm`;
        vaultSpecs.innerHTML = `
          <div><span>${lang === 'fr' ? 'EMPLACEMENT' : 'PLACEMENT'}</span><strong>${zone}</strong></div>
          <div><span>${lang === 'fr' ? 'MATIÈRES' : 'MATERIALS'}</span><strong>${mats}</strong></div>
          <div><span>${lang === 'fr' ? 'DIMENSIONS' : 'DIMENSIONS'}</span><strong>${dims}</strong></div>
          <div><span>TRIANGLES</span><strong>${m.tris.toLocaleString(lang === 'fr' ? 'fr-FR' : 'en-US')}</strong></div>
        `;
      }
    }

    function selectVaultModel(slug) {
      if (!bySlug.has(slug)) return;
      activeVaultSlug = slug;
      if (vaultStage) vaultStage.show(slug);
      renderVaultInfo(slug);
      vaultList.querySelectorAll('.vault-pill').forEach((p) => {
        p.setAttribute('aria-pressed', p.dataset.slug === slug ? 'true' : 'false');
      });
    }

    function buildVaultPills() {
      const lang = getLang();
      vaultList.innerHTML = '';
      MODELS.forEach((m) => {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'vault-pill';
        btn.dataset.slug = m.slug;
        btn.setAttribute('aria-pressed', m.slug === activeVaultSlug ? 'true' : 'false');
        btn.textContent = m[lang] || m.fr;
        btn.addEventListener('click', () => selectVaultModel(m.slug));
        vaultList.appendChild(btn);
      });
    }

    buildVaultPills();
    selectVaultModel(activeVaultSlug);

    if (vaultSpinBtn) {
      vaultSpinBtn.addEventListener('click', () => {
        spinning = !spinning;
        if (vaultStage) vaultStage.setAutoRotate(spinning);
        vaultSpinBtn.setAttribute('aria-pressed', spinning ? 'true' : 'false');
      });
    }

    if (vaultResetBtn) {
      vaultResetBtn.addEventListener('click', () => {
        if (vaultStage) vaultStage.resetView();
      });
    }

    window.addEventListener('kiffeurs:lang', () => {
      buildVaultPills();
      renderVaultInfo(activeVaultSlug);
    });

    // Global hook so the 110-item catalogue can jump straight to any 3D jewel
    window.openJewelInVault = (slug) => {
      if (!bySlug.has(slug)) return;
      selectVaultModel(slug);
      const sec = document.getElementById('bijoux');
      if (sec) sec.scrollIntoView({ behavior: 'smooth', block: 'start' });
    };
  }
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initShowrooms);
} else {
  initShowrooms();
}
