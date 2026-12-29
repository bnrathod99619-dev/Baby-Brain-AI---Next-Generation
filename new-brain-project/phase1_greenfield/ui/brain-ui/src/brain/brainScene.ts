import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

import { contractConnections } from "./connections";
import { regionCatalog } from "./regionCatalog";

export type SceneResult =
  | { readonly kind: "rendered"; readonly dispose: () => void }
  | { readonly kind: "unavailable"; readonly reason: string };

export function renderBrainScene(
  container: HTMLElement,
  onSelect: (moduleId: string) => void,
): SceneResult {
  try {
    const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setClearColor(0x040714, 1);
    container.replaceChildren(renderer.domElement);
    renderer.domElement.setAttribute(
      "aria-label",
      "સ્થિર holographic module map; dragથી ફેરવો, scrollથી zoom કરો; accessible module list બાજુમાં છે",
    );
    renderer.domElement.tabIndex = 0;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(42, 1, 0.1, 100);
    camera.position.set(0, 0.5, 15);
    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enablePan = false;
    controls.minDistance = 8;
    controls.maxDistance = 23;
    controls.enableDamping = false;

    const brain = new THREE.Group();
    scene.add(brain);
    const shell = new THREE.Mesh(
      new THREE.IcosahedronGeometry(2.15, 3),
      new THREE.MeshBasicMaterial({
        color: 0x6844e9,
        wireframe: true,
        transparent: true,
        opacity: 0.09,
        depthWrite: false,
      }),
    );
    shell.scale.set(1.18, 0.87, 0.82);
    brain.add(shell);

    const halo = new THREE.Mesh(
      new THREE.IcosahedronGeometry(2.04, 4),
      new THREE.MeshBasicMaterial({
        color: 0x233d9b,
        transparent: true,
        opacity: 0.08,
        side: THREE.DoubleSide,
        depthWrite: false,
      }),
    );
    halo.scale.copy(shell.scale);
    brain.add(halo);

    for (let i = 0; i < 13; i += 1) {
      const points: THREE.Vector3[] = [];
      const latitude = (i / 12 - 0.5) * Math.PI * 0.88;
      for (let j = 0; j <= 100; j += 1) {
        const longitude = (j / 100) * Math.PI * 2;
        const ripple = 1 + 0.035 * Math.sin(longitude * 7 + i * 1.7);
        points.push(
          new THREE.Vector3(
            2.5 * Math.cos(latitude) * Math.cos(longitude) * ripple,
            1.85 * Math.sin(latitude) + 0.06 * Math.sin(longitude * 4 + i),
            1.72 * Math.cos(latitude) * Math.sin(longitude) * ripple,
          ),
        );
      }
      brain.add(
        new THREE.Line(
          new THREE.BufferGeometry().setFromPoints(points),
          new THREE.LineBasicMaterial({
            color: i % 2 === 0 ? 0x9762ff : 0x36bfff,
            transparent: true,
            opacity: 0.22,
            blending: THREE.AdditiveBlending,
            depthWrite: false,
          }),
        ),
      );
    }

    const nodeById = new Map<string, THREE.Mesh>();
    for (const [index, region] of regionCatalog.entries()) {
      const node = new THREE.Mesh(
        new THREE.SphereGeometry(0.18, 20, 16),
        new THREE.MeshBasicMaterial({
          color: region.visualKind === "external-shell" ? 0xd7b5ff : 0x8beeff,
        }),
      );
      node.position.set(...region.position);
      node.userData.moduleId = region.moduleId;
      nodeById.set(region.moduleId, node);
      scene.add(node);

      const ring = new THREE.Mesh(
        new THREE.TorusGeometry(0.32, 0.012, 8, 48),
        new THREE.MeshBasicMaterial({
          color: index % 2 === 0 ? 0x63dfff : 0xb977ff,
          transparent: true,
          opacity: 0.85,
        }),
      );
      node.add(ring);
      const glow = new THREE.Mesh(
        new THREE.SphereGeometry(0.32, 16, 12),
        new THREE.MeshBasicMaterial({
          color: index % 2 === 0 ? 0x267dff : 0x994fff,
          transparent: true,
          opacity: 0.13,
          blending: THREE.AdditiveBlending,
          depthWrite: false,
        }),
      );
      node.add(glow);
    }

    for (const [index, connection] of contractConnections.entries()) {
      const source = nodeById.get(connection.source);
      const target = nodeById.get(connection.target);
      if (!source || !target) {
        continue;
      }
      const midpoint = source.position.clone().add(target.position).multiplyScalar(0.5);
      midpoint.z -= 0.45 + (index % 3) * 0.16;
      const curve = new THREE.QuadraticBezierCurve3(
        source.position,
        midpoint,
        target.position,
      );
      const line = new THREE.Line(
        new THREE.BufferGeometry().setFromPoints(curve.getPoints(32)),
        new THREE.LineDashedMaterial({
          color: index % 2 === 0 ? 0x58c9ff : 0xa86cff,
          dashSize: 0.16,
          gapSize: 0.08,
          transparent: true,
          opacity: 0.55,
          blending: THREE.AdditiveBlending,
          depthWrite: false,
        }),
      );
      line.computeLineDistances();
      scene.add(line);
    }

    const render = (): void => renderer.render(scene, camera);
    controls.addEventListener("change", render);
    const resize = (): void => {
      const width = Math.max(container.clientWidth, 1);
      const height = Math.max(container.clientHeight, 1);
      camera.aspect = width / height;
      camera.updateProjectionMatrix();
      renderer.setSize(width, height, false);
      render();
    };

    const raycaster = new THREE.Raycaster();
    const pointer = new THREE.Vector2();
    let pointerStart: { x: number; y: number } | undefined;
    const handlePointerDown = (event: PointerEvent): void => {
      pointerStart = { x: event.clientX, y: event.clientY };
    };
    const handlePointerUp = (event: PointerEvent): void => {
      const start = pointerStart;
      pointerStart = undefined;
      if (!start || Math.hypot(event.clientX - start.x, event.clientY - start.y) > 5) {
        return;
      }
      const bounds = renderer.domElement.getBoundingClientRect();
      if (!bounds.width || !bounds.height) {
        return;
      }
      pointer.x = ((event.clientX - bounds.left) / bounds.width) * 2 - 1;
      pointer.y = -((event.clientY - bounds.top) / bounds.height) * 2 + 1;
      raycaster.setFromCamera(pointer, camera);
      const [hit] = raycaster.intersectObjects([...nodeById.values()], false);
      const moduleId: unknown = hit?.object.userData.moduleId;
      if (typeof moduleId === "string") {
        onSelect(moduleId);
      }
    };

    const resizeObserver = new ResizeObserver(resize);
    resizeObserver.observe(container);
    renderer.domElement.addEventListener("pointerdown", handlePointerDown);
    renderer.domElement.addEventListener("pointerup", handlePointerUp);
    resize();

    return {
      kind: "rendered",
      dispose: () => {
        resizeObserver.disconnect();
        controls.removeEventListener("change", render);
        controls.dispose();
        renderer.domElement.removeEventListener("pointerdown", handlePointerDown);
        renderer.domElement.removeEventListener("pointerup", handlePointerUp);
        scene.traverse((object) => {
          if (object instanceof THREE.Mesh || object instanceof THREE.Line) {
            object.geometry.dispose();
            const materials = Array.isArray(object.material)
              ? object.material
              : [object.material];
            for (const material of materials) {
              material.dispose();
            }
          }
        });
        renderer.dispose();
        container.replaceChildren();
      },
    };
  } catch (error) {
    const reason =
      error instanceof Error ? error.message : "WebGL renderer unavailable.";
    return { kind: "unavailable", reason };
  }
}
