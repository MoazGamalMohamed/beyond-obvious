// Standard camera shots of the city (road along x at z = 0, buildings north at z < 0, park south at z 12..72).
export const SHOTS = {
  AER_HI: { p: [-90, 300, 330], p2: [-50, 285, 300], look: [20, 120, -90], fov: 48 },
  AER_MID: { p: [120, 150, 190], p2: [95, 140, 165], look: [0, 30, -60], fov: 50 },
  AER_LOW: { p: [70, 60, 110], p2: [50, 55, 95], look: [0, 10, -30], fov: 50 },
  WIDE: { p: [-48, 36, 92], p2: [-16, 31, 80], look: [0, 10, -22], fov: 50 },
  STREET: { p: [-70, 1.7, 7.5], p2: [-58, 1.7, 7.0], look: [30, 4, -2], fov: 55 },
  ROAD: { p: [36, 15, 6], p2: [24, 13, 5], look: [-6, 1, -2], fov: 50 },
  FACADE: { p: [-36, 38, 26], p2: [-22, 34, 20], look: [0, 10, -32], fov: 52 },
  UP: { p: [-6, 1.8, 30], p2: [4, 1.8, 28], look: [0, 60, -10], fov: 75 },
  PARK: { p: [-34, 16, 86], p2: [-18, 15, 81], look: [0, 1, 36], fov: 55 },
};
