"use client";

import { Canvas } from "@react-three/fiber";

function StructuralFrame() {
  const columns = [];
  const beams = [];

  for (let x = 0; x <= 6; x += 1) {
    for (let y = 0; y <= 4; y += 1) {
      columns.push(
        <mesh key={`c-${x}-${y}`} position={[x - 3, 0.75, y - 2]}>
          <boxGeometry args={[0.08, 1.5, 0.08]} />
          <meshStandardMaterial color="#64748b" />
        </mesh>,
      );
    }
  }

  for (let level = 0; level <= 3; level += 1) {
    for (let y = 0; y <= 4; y += 1) {
      beams.push(
        <mesh key={`bx-${level}-${y}`} position={[0, level * 0.5, y - 2]}>
          <boxGeometry args={[6.1, 0.04, 0.04]} />
          <meshStandardMaterial color="#0f766e" />
        </mesh>,
      );
    }

    for (let x = 0; x <= 6; x += 1) {
      beams.push(
        <mesh key={`by-${level}-${x}`} position={[x - 3, level * 0.5, 0]}>
          <boxGeometry args={[0.04, 0.04, 4.1]} />
          <meshStandardMaterial color="#0f766e" />
        </mesh>,
      );
    }
  }

  return (
    <group rotation={[0, -0.45, 0]}>
      {columns}
      {beams}
    </group>
  );
}

export function ModelViewer() {
  return (
    <Canvas camera={{ position: [5, 4, 7], fov: 45 }}>
      <color attach="background" args={["#eef2f6"]} />
      <ambientLight intensity={0.7} />
      <directionalLight position={[5, 8, 4]} intensity={1.2} />
      <gridHelper args={[8, 8, "#94a3b8", "#cbd5e1"]} />
      <StructuralFrame />
    </Canvas>
  );
}
