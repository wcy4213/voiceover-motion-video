import React, { useEffect, useMemo, useState } from "react";
import { Easing, continueRender, delayRender, interpolate, staticFile } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { TextGeometry } from "three/examples/jsm/geometries/TextGeometry.js";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { Font } from "three/examples/jsm/loaders/FontLoader.js";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
import hanHeavy from "../../public/fonts/hanheavy-num.typeface.json";

// kit3d: shared layer for one-shot 3D breakdown videos (9:16, three.js via @remotion/three).
// One keyframed camera through the whole film, transparent canvas + shadow catcher + RoomEnvironment reflections,
// textures preloaded OUTSIDE the canvas (otherwise frame 0 renders blank).
// Rules: everything is a function of the frame f (no useFrame, clocks or unseeded random).
// 3D Chinese only from the FONT subset (digits A-Z 万 亿 倍 天 季 年 零 . % $ x ~ < >); any other Chinese stays a 2D label (see project()).
// Render with --gl=angle.

// palette (brand v2 example tokens; override with setTheme)
export const C = { ink: "#0B0B0F", lilac: "#C7B5FA", purple: "#6E4DE2", soft: "#D9CFFD", royal: "#143CBE", lime: "#CFFF5D", red: "#E5484D", steel: "#8E95A8" };
export const setTheme = (t) => Object.assign(C, t);
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };
export const EXPO = Easing.bezier(0.16, 1, 0.3, 1);
export const prog = (f, at, dur = 16, easing = EXPO) => interpolate(f - at, [0, dur], [0, 1], { ...cl, easing });
export const kick = (f, at, dur = 12) => (f < at ? 0 : interpolate(f - at, [0, dur], [1, 0], cl));

export const FOV = 30;
export const OFFY = 170; // setViewOffset lifts the optical centre to y≈790 (middle of the 330–1250 content band)
export const FONT = new Font(hanHeavy);
export const EZ = { lin: (t) => t, ease: Easing.inOut(Easing.quad), whip: Easing.bezier(0.75, 0, 0.25, 1) };
export const WHIP_MAX = 12;
export const SHAKE_MIN = 0.07;
export const lerp3 = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
// impact shake: deterministic, decays over 14 frames from `at`
export const shake = (f, at, amp) => {
  const k = kick(f, at, 14);
  return k <= 0 ? [0, 0, 0] : [Math.sin((f - at) * 2.7) * amp * k, Math.cos((f - at) * 3.3) * amp * k * 0.7, 0];
};
// camera keys K = [[frame, {pos, tgt}, "lin"|"ease"|"whip"], ...] (3rd item = easing INTO that key); shakes = [[at, amp], ...]
export const camFromKeys = (K, f, shakes = []) => {
  let pos = K[0][1].pos, tgt = K[0][1].tgt;
  if (f >= K[K.length - 1][0]) ({ pos, tgt } = K[K.length - 1][1]);
  else
    for (let i = 1; i < K.length; i++) {
      if (f < K[i][0]) {
        const [fa, v0] = K[i - 1];
        const [f1, v1, ez] = K[i];
        const f0 = ez === "whip" ? Math.max(fa, f1 - WHIP_MAX) : fa; // a whip only uses the last WHIP_MAX frames of its segment (longer = sweeping an empty table)
        const t = f <= f0 ? 0 : EZ[ez](Math.min(1, (f - f0) / Math.max(1, f1 - f0)));
        pos = lerp3(v0.pos, v1.pos, t);
        tgt = lerp3(v0.tgt, v1.tgt, t);
        break;
      }
    }
  // shake quota: only real turning points (amp >= SHAKE_MIN); one review counted 37 shakes in a film, far too many
  const s = shakes.filter(([, amp]) => amp >= SHAKE_MIN).reduce((acc, [at, amp]) => { const d = shake(f, at, amp); return [acc[0] + d[0], acc[1] + d[1]]; }, [0, 0]);
  return { pos: [pos[0] + s[0], pos[1] + s[1], pos[2]], tgt };
};
// camera speed -> blur px during whips
export const blurFrom = (camFn, f) => {
  const a = camFn(f), b = camFn(f - 1);
  return Math.min(10, Math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1], a.pos[2] - b.pos[2]) * 9);
};
// 3D point -> screen px with an off-screen twin camera, so 2D labels can follow 3D objects
const _pc = new THREE.PerspectiveCamera(FOV, 1080 / 1920, 0.1, 500);
_pc.setViewOffset(1080, 1920, 0, OFFY, 1080, 1920);
export const project = (cam, p) => {
  _pc.position.set(...cam.pos);
  _pc.lookAt(...cam.tgt);
  _pc.updateMatrixWorld();
  const v = new THREE.Vector3(...p).project(_pc);
  return [(v.x + 1) * 540, (1 - v.y) * 960];
};

// ───────── textures: public/<texBase>/<name>.png, cached by name; call useTex({key: name}) outside the canvas ─────────
let TEX_BASE = "tex";
export const setTexBase = (dir) => { TEX_BASE = dir; };
const TEXC = new Map();
const loadOne = (n) => {
  if (!TEXC.has(n))
    TEXC.set(n, new THREE.TextureLoader().loadAsync(staticFile(n.startsWith("logos/") ? `${n}.png` : `${TEX_BASE}/${n}.png`)).then((tx) => {
      tx.colorSpace = THREE.SRGBColorSpace;
      tx.anisotropy = 8;
      return tx;
    }));
  return TEXC.get(n);
};
export const useTex = (map) => {
  const key = JSON.stringify(map);
  const [T, setT] = useState(null);
  const [h] = useState(() => delayRender(`kit3d tex ${key.slice(0, 60)}`));
  useEffect(() => {
    Promise.all(Object.entries(map).map(([k, n]) => loadOne(n).then((tx) => [k, tx])))
      .then((arr) => { setT(Object.fromEntries(arr)); continueRender(h); })
      .catch((e) => { console.error(e); continueRender(h); });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key]);
  return T;
};
// after mount, wait two rAFs (first frame really drawn) before releasing the screenshot
export const useCanvasReady = () => {
  const [h] = useState(() => delayRender("kit3d canvas first draw"));
  return () => requestAnimationFrame(() => requestAnimationFrame(() => continueRender(h)));
};

export const Env = () => {
  const { gl, scene } = useThree();
  useMemo(() => {
    const pm = new THREE.PMREMGenerator(gl);
    scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
    scene.environmentIntensity = 0.55;
  }, [gl, scene]);
  return null;
};
export const CamRig = ({ cam }) => {
  const { camera } = useThree();
  camera.fov = FOV;
  camera.near = 0.1;
  camera.far = 500;
  camera.setViewOffset(1080, 1920, 0, OFFY, 1080, 1920);
  camera.position.set(...cam.pos);
  camera.lookAt(...cam.tgt);
  camera.updateProjectionMatrix();
  return null;
};
export const KeyLight = ({ tgt }) => {
  const t = useMemo(() => new THREE.Object3D(), []);
  t.position.set(...tgt);
  return (
    <>
      <primitive object={t} />
      <directionalLight target={t} position={[tgt[0] - 4, tgt[1] + 10, tgt[2] + 6]} intensity={2.4} castShadow shadow-mapSize-width={2048} shadow-mapSize-height={2048}
        shadow-camera-left={-7} shadow-camera-right={7} shadow-camera-top={7} shadow-camera-bottom={-7} shadow-camera-near={0.5} shadow-camera-far={40} shadow-bias={-0.0004} shadow-radius={6} />
    </>
  );
};

// ───────── materials & small props ─────────
export const M = {
  paper: () => <meshPhysicalMaterial color="#FFFFFF" roughness={0.38} clearcoat={0.5} clearcoatRoughness={0.3} />,
  ink: () => <meshStandardMaterial color="#2B2833" metalness={0.5} roughness={0.32} />,
  lilacGlow: (s = 1.2) => <meshStandardMaterial color={C.lilac} emissive={C.lilac} emissiveIntensity={s} />,
  red: () => <meshPhysicalMaterial color={C.red} roughness={0.4} clearcoat={0.4} />,
  coin: () => <meshStandardMaterial color={C.lilac} metalness={0.35} roughness={0.3} />,
  steel: (s = 0) => <meshStandardMaterial color={C.steel} emissive={C.steel} emissiveIntensity={s} metalness={0.4} roughness={0.35} />,
};
// textured face (same map as emissive so it stays bright)
export const Face = ({ map, w, h, z = 0, y = 0, x = 0, rot = [0, 0, 0], tint = "#FFFFFF", glow = 0.28 }) =>
  map ? (
    <mesh position={[x, y, z]} rotation={rot}>
      <planeGeometry args={[w, h]} />
      <meshStandardMaterial map={map} emissiveMap={map} emissive={tint} emissiveIntensity={glow} roughness={0.6} />
    </mesh>
  ) : null;
export const Slab = ({ w, h, d, r = 0.06, mat = M.paper, children, ...p }) => {
  const geo = useMemo(() => new RoundedBoxGeometry(w, h, d, 4, Math.min(r, d / 2 - 0.001)), [w, h, d, r]);
  return (
    <group {...p}>
      <mesh geometry={geo} castShadow receiveShadow>{mat()}</mesh>
      {children}
    </group>
  );
};
// small server rack: ink body + lilac tray lights
export const Rack = ({ w = 0.9, h = 1.7, d = 0.7, lit = 1, ...p }) => (
  <group {...p}>
    <mesh position={[0, h / 2, 0]} castShadow>
      <boxGeometry args={[w, h, d]} />
      {M.ink()}
    </mesh>
    {Array.from({ length: 9 }).map((_, i) => (
      <mesh key={i} position={[-w * 0.16, h * 0.12 + i * h * 0.085, d / 2 + 0.006]}>
        <boxGeometry args={[w * 0.46, h * 0.022, 0.01]} />
        {M.lilacGlow(0.6 + 1.4 * lit)}
      </mesh>
    ))}
    <mesh position={[0, h - h * 0.05, d / 2 + 0.006]}>
      <boxGeometry args={[w * 0.9, h * 0.06, 0.01]} />
      <meshStandardMaterial color="#111" />
    </mesh>
  </group>
);
// extruded 3D numbers/units from the FONT subset
export const useText3D = (str, size = 1, depth = 0.4) =>
  useMemo(() => {
    const g = new TextGeometry(str, { font: FONT, size, depth, curveSegments: 6, bevelEnabled: true, bevelThickness: depth * 0.08, bevelSize: size * 0.018, bevelSegments: 2 });
    g.computeBoundingBox();
    const bb = g.boundingBox;
    return { g, w: bb.max.x - bb.min.x, x0: bb.min.x, h: bb.max.y - bb.min.y };
  }, [str, size, depth]);
export const TextMesh = ({ t, face = C.ink, side = C.lilac, ...p }) => (
  <mesh geometry={t.g} castShadow {...p}>
    <meshStandardMaterial attach="material-0" color={face} roughness={0.55} metalness={0.05} />
    <meshStandardMaterial attach="material-1" color={side} roughness={0.4} metalness={0.15} emissive={side} emissiveIntensity={0.12} />
  </mesh>
);
export const Ring = ({ f, at, color = C.lime, r = 0.6, grow = 2.6, ...p }) => {
  if (f < at || f > at + 18) return null;
  const t = prog(f, at, 18, EXPO);
  return (
    <mesh {...p} scale={0.3 + grow * t}>
      <torusGeometry args={[r, 0.035, 12, 64]} />
      <meshBasicMaterial color={color} transparent opacity={1 - t} toneMapped={false} />
    </mesh>
  );
};
export const vis = (f, a, b) => f >= a && f <= b;

export const Stage3D = ({ cam, children }) => (
  <>
    <Env />
    <CamRig cam={cam} />
    <ambientLight intensity={0.55} />
    <KeyLight tgt={cam.tgt} />
    <directionalLight position={[cam.tgt[0] + 5, 4, -4]} intensity={0.8} color={C.lilac} />
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[cam.tgt[0], 0, 0]} receiveShadow>
      <planeGeometry args={[60, 60]} />
      <shadowMaterial transparent opacity={0.16} />
    </mesh>
    {children}
  </>
);
// canvas: load texMap first -> mount ThreeCanvas (transparent + shadows) -> props in render(T); blur = whip blur, dim = darken/defocus 0–1
export const WorldCanvas = ({ cam, texMap = {}, blur = 0, dim = 0, render }) => {
  const T = useTex(texMap);
  const ready = useCanvasReady();
  return (
    <div style={{ position: "absolute", inset: 0, filter: blur > 0.4 || dim > 0 ? `blur(${blur + dim * 6}px)` : "none", opacity: 1 - dim * 0.55 }}>
      {T && (
        <ThreeCanvas width={1080} height={1920} shadows style={{ backgroundColor: "transparent" }} gl={{ antialias: true, alpha: true }} camera={{ fov: FOV, near: 0.1, far: 500, position: cam.pos }} onCreated={ready}>
          <Stage3D cam={cam}>{render(T)}</Stage3D>
        </ThreeCanvas>
      )}
    </div>
  );
};
