// BOUNTY Envelope Engine — 3D massing view (three.js, vendored). Feet; x = frontage, z = depth (street at z<0), y = up.
import * as THREE from "three";
import { OrbitControls } from "./vendor/OrbitControls.js";

const C = { lot: 0x7ce8c3, base: 0x2fd39a, upper: 0x5aa2ff, env: 0xe6c976, curb: 0x9bb0aa, text: "#eef4f2", grid: 0x16232b };

function label(text, { color = C.text, size = 44, bg = "rgba(5,8,10,.78)" } = {}) {
  const pad = 14, font = `600 ${size}px JetBrains Mono, Menlo, monospace`;
  const c = document.createElement("canvas"), g = c.getContext("2d");
  g.font = font; const w = Math.ceil(g.measureText(text).width) + pad * 2, h = size + pad * 2;
  c.width = w; c.height = h; g.font = font;
  g.fillStyle = bg; g.fillRect(0, 0, w, h); g.fillStyle = color; g.textBaseline = "middle"; g.fillText(text, pad, h / 2 + 2);
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, depthTest: false, transparent: true }));
  s.renderOrder = 10; s.userData.aspect = w / h; return s;
}
function line(points, color, dashed = false) {
  const geo = new THREE.BufferGeometry().setFromPoints(points.map((p) => new THREE.Vector3(...p)));
  const mat = dashed ? new THREE.LineDashedMaterial({ color, dashSize: 4, gapSize: 3 }) : new THREE.LineBasicMaterial({ color });
  const l = new THREE.Line(geo, mat); if (dashed) l.computeLineDistances(); return l;
}
function boxEdges(x0, x1, y0, y1, z0, z1, color, dashed) {
  const g = new THREE.Group();
  const P = (x, y, z) => [x, y, z];
  const loops = [[P(x0, y0, z0), P(x1, y0, z0), P(x1, y0, z1), P(x0, y0, z1), P(x0, y0, z0)], [P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1), P(x0, y1, z0)]];
  loops.forEach((l) => g.add(line(l, color, dashed)));
  [[x0, z0], [x1, z0], [x1, z1], [x0, z1]].forEach(([x, z]) => g.add(line([P(x, y0, z), P(x, y1, z)], color, dashed)));
  return g;
}
function solid(x0, x1, y0, y1, z0, z1, color, opacity) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0),
    new THREE.MeshStandardMaterial({ color, transparent: opacity < 1, opacity, roughness: 0.7, metalness: 0.05 }));
  m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
  const e = new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry), new THREE.LineBasicMaterial({ color: 0x05080a, transparent: true, opacity: 0.55 }));
  m.add(e); return m;
}

export class MassingView {
  constructor(el) {
    this.el = el;
    this.renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
    this.renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
    el.appendChild(this.renderer.domElement);
    this.scene = new THREE.Scene();
    this.camera = new THREE.PerspectiveCamera(38, 1, 1, 5000);
    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.enableDamping = true;
    this.scene.add(new THREE.HemisphereLight(0xffffff, 0x223344, 1.1));
    const sun = new THREE.DirectionalLight(0xffffff, 1.4); sun.position.set(-300, 500, -250); this.scene.add(sun);
    this.root = new THREE.Group(); this.scene.add(this.root);
    this.labels = [];
    this.dark = true; this.applyTheme();
    new ResizeObserver(() => this.resize()).observe(el); this.resize();
    const tick = () => { this.controls.update(); this.scaleLabels(); this.renderer.render(this.scene, this.camera); requestAnimationFrame(tick); };
    tick();
  }
  applyTheme() { this.scene.background = new THREE.Color(this.dark ? 0x070b0e : 0xffffff); }
  resize() {
    const w = this.el.clientWidth || 600, h = this.el.clientHeight || 420;
    this.renderer.setSize(w, h); this.camera.aspect = w / h; this.camera.updateProjectionMatrix();
  }
  addLabel(text, pos, opts) { const s = label(text, opts); s.position.set(...pos); s.userData.h = opts?.h || 1; this.root.add(s); this.labels.push(s); }
  scaleLabels() {
    for (const s of this.labels) {
      const d = this.camera.position.distanceTo(s.position);
      const h = d * 0.035 * s.userData.h; s.scale.set(h * s.userData.aspect, h, 1);
    }
  }

  /** site = engine output; tierKey = "std" | "uap" */
  draw(site, tierKey = "std") {
    this.root.clear(); this.labels = [];
    const t = site.result.tiers[tierKey];
    const W = site.summary.frontage, D = site.summary.depth, type = site.summary.lotType;
    const sw = 15;   // sidewalk, for the curb line (approximate; mapped sidewalk widths vary)
    // ground + lot
    const grid = new THREE.GridHelper(Math.max(W, D) * 3, 30, C.grid, C.grid); grid.position.set(W / 2, -0.05, D / 2); this.root.add(grid);
    this.root.add(line([[0, 0, 0], [W, 0, 0], [W, 0, D], [0, 0, D], [0, 0, 0]], C.lot));
    // curb line(s)
    this.root.add(line([[-25, 0, -sw], [W + 25, 0, -sw]], C.curb, true));
    this.addLabel("CURB", [-25, 0, -sw - 6], { size: 34, color: "#9bb0aa", h: 0.7 });
    this.addLabel(`${site.street || "STREET"}${site.wideLabel ? " · " + site.wideLabel : ""}`, [W / 2, 0, -sw - 16], { size: 34, color: "#9bb0aa", h: 0.8 });
    if (type === "corner") { this.root.add(line([[W + sw, 0, -25], [W + sw, 0, D + 10]], C.curb, true)); }
    if (type === "through") { this.root.add(line([[-25, 0, D + sw], [W + 25, 0, D + sw]], C.curb, true)); }
    this.addLabel(`${W.toFixed(1)}' FRONTAGE`, [W / 2, 2, -4], { color: "#7ce8c3", h: 0.85 });
    this.addLabel(`${D.toFixed(1)}' DEEP`, [-4, 2, D / 2], { color: "#7ce8c3", h: 0.85 });

    if (!t.geometry) { this.frame(W, D, 40); return; }
    const g = t.geometry, h = t.heights, ftf = 10;
    // fittable floors, grouped into blocks of identical plates
    let run = null; const runs = [];
    for (const f of g.floors) {
      const k = `${f.plateW}|${f.plateD}|${f.setback}|${f.plate}`;
      if (run && run.k === k) run.top = f.top; else { run = { k, f, bottom: f.bottom, top: f.top }; runs.push(run); }
    }
    for (const r of runs) {
      const f = r.f; if (f.plate <= 0) continue;
      const z0 = f.setback ? g.setbackFront : 0;
      const depthPlate = f.plate / Math.max(1, f.plateW);           // coverage-capped plates shrink in depth
      const x1 = f.plateW;
      let za = z0, zb = z0 + Math.min(f.plateD, depthPlate);
      if (type === "through") { za = f.setback ? g.setbackFront : 0; zb = za + Math.min(f.plateD, depthPlate); }
      this.root.add(solid(0, x1, r.bottom, r.top, za, zb, f.setback ? C.upper : C.base, f.setback ? 0.82 : 0.95));
    }
    // legal envelope (dashed): street wall to base height, setback to max height
    const ryLow = g.floors[0]?.rearYard ?? 0, ryHigh = g.floors[g.floors.length - 1]?.rearYard ?? ryLow;
    const sF = g.setbackFront, sS = type === "corner" ? g.setbackSide : 0, extraRear = type === "through" ? sF : 0;
    this.root.add(boxEdges(0, W, 0, h.base, 0, D - ryLow, C.env, true));
    this.root.add(boxEdges(0, W - sS, h.base, h.height, sF, D - ryHigh - extraRear, C.env, true));
    // height callouts
    this.addLabel(`BASE MAX ${h.base}'`, [W + 6, h.base, 0], { color: "#e6c976" });
    this.addLabel(`HEIGHT MAX ${h.height}'`, [W + 6, h.height, sF], { color: "#e6c976" });
    this.root.add(line([[W + 2, h.base, 0], [W + 2, h.base, D - ryLow]], C.env));
    this.root.add(line([[W + 2, h.height, sF], [W + 2, h.height, D - ryHigh - extraRear]], C.env));
    if (ryLow > 0) this.addLabel(`REAR YARD ${ryLow}'`, [W / 2, 1, D - ryLow / 2], { size: 30, color: "#9bb0aa", h: 0.7 });
    this.addLabel(`${g.nFloors} FL · ${t.fittable.toLocaleString()} SF FITS`, [W / 2, h.height + 10, D / 3], { color: "#2fd39a" });
    this.frame(W, D, h.height);
  }
  frame(W, D, H) {
    const r = Math.max(W, D, H) * 1.9;
    this.controls.target.set(W / 2, H * 0.38, D / 2);
    this.camera.position.set(W / 2 - r * 0.75, H * 0.55 + r * 0.45, -r * 0.8);
    this.camera.far = r * 20; this.camera.updateProjectionMatrix();
  }
  png(light = true) {
    const was = this.dark; this.dark = !light; this.applyTheme();
    this.renderer.render(this.scene, this.camera);
    const url = this.renderer.domElement.toDataURL("image/png");
    this.dark = was; this.applyTheme(); return url;
  }
}
