// A 19th-century gentleman's head and shoulders, origin = middle of the face (about 80 x 98 units).
// Big moustache, sideburns, bow tie; the mouth and chin stay visible. hat: 0 none, 1 bowler, 2 boater, 3 flat cap, 4 top hat
export const gent = (g, o = {}) => { const { hair = '#6a4630', coat = '#3a4a7a', tie = '#c8402a', skin = '#f6c698', hat = 0, hc = '#7a4a2a', band = '#2a1a2a', specs = 0, chops = 1, mo = 1, bl = 1, wink = 0, t = 0, happy = 1, ink = '#2a1530', lw = 10, part = 1, bust = 1, brow = 0 } = o;
  g.save(); g.lineJoin = g.lineCap = 'round'; g.strokeStyle = ink; g.lineWidth = lw;
  const path = (f, fill, st = 1) => { g.beginPath(); f(); if (fill) { g.fillStyle = fill; g.fill(); } if (st) g.stroke(); };
  if (bust) { path(() => { g.moveTo(-178, 270); g.quadraticCurveTo(-160, 122, -40, 108); g.lineTo(40, 108); g.quadraticCurveTo(160, 122, 178, 270); g.closePath(); }, coat);
    path(() => { g.moveTo(-46, 104); g.lineTo(0, 200); g.lineTo(46, 104); g.closePath(); }, '#fff8ea');
    path(() => { g.moveTo(-4, 122); g.lineTo(-50, 98); g.lineTo(-50, 150); g.closePath(); g.moveTo(4, 122); g.lineTo(50, 98); g.lineTo(50, 150); g.closePath(); }, tie); path(() => g.arc(0, 123, 12, 0, 7), tie); }
  for (const s of [-1, 1]) path(() => g.ellipse(s * 82, -6, 17, 24, 0, 0, 7), skin);
  path(() => { g.ellipse(0, 0, 80, 98, 0, 0, 7); }, skin);
  if (chops) for (const s of [-1, 1]) path(() => { g.moveTo(s * 80, -34); g.quadraticCurveTo(s * 96, 40, s * 62, 74); g.quadraticCurveTo(s * 54, 40, s * 58, -20); g.closePath(); }, hair);
  // hair, combed to one side
  if (hat == 0) path(() => { g.moveTo(-86, -22); g.quadraticCurveTo(-104, -118, -8, -122); g.quadraticCurveTo(104, -126, 86, -22); g.quadraticCurveTo(74, -58, 30 * part, -78); g.quadraticCurveTo(-20 * part, -52, -62, -58); g.quadraticCurveTo(-78, -46, -86, -22); g.closePath(); }, hair);
  // eyes, brows, nose, cheeks
  for (const s of [-1, 1]) { const c = wink && s > 0 ? .12 : bl; g.fillStyle = ink; g.beginPath(); g.ellipse(s * 32, -10, 9, 14 * c, 0, 0, 7); g.fill(); g.save(); g.strokeStyle = hair; g.lineWidth = lw * 1.25; g.beginPath(); g.moveTo(s * 16, -40 - brow); g.quadraticCurveTo(s * 34, -50 - brow, s * 52, -40); g.stroke(); g.restore(); g.fillStyle = 'rgba(240,110,70,.30)'; g.beginPath(); g.ellipse(s * 48, 24, 15, 10, 0, 0, 7); g.fill(); }
  path(() => { g.moveTo(-4, -2); g.quadraticCurveTo(-18, 24, 6, 24); }, null);
  if (specs) { g.lineWidth = lw * .7; for (const s of [-1, 1]) path(() => g.arc(s * 32, -8, 25, 0, 7), null); path(() => { g.moveTo(-8, -10); g.lineTo(8, -10); }, null); g.lineWidth = lw; }
  // open smile under the moustache
  path(() => { g.moveTo(-24, 58); g.quadraticCurveTo(0, happy ? 86 : 62, 24, 58); g.closePath(); }, '#8a2430');
  if (mo) path(() => { const w = .05 * Math.sin(t * 6); g.moveTo(0, 38); g.bezierCurveTo(20, 24, 48, 34, 64, 26 - 60 * w); g.bezierCurveTo(62, 56, 26, 64, 0, 50); g.bezierCurveTo(-26, 64, -62, 56, -64, 26 + 60 * w); g.bezierCurveTo(-48, 34, -20, 24, 0, 38); g.closePath(); }, hair);
  if (hat == 1) { path(() => { g.moveTo(-84, -58); g.bezierCurveTo(-86, -176, 86, -176, 84, -58); g.closePath(); }, hc); path(() => { g.moveTo(-84, -60); g.lineTo(-84, -84); g.lineTo(84, -84); g.lineTo(84, -60); g.closePath(); }, band); path(() => { g.moveTo(-124, -70); g.quadraticCurveTo(0, -34, 124, -70); g.quadraticCurveTo(112, -42, 0, -30); g.quadraticCurveTo(-112, -42, -124, -70); g.closePath(); }, hc); }
  if (hat == 2) { path(() => { g.rect(-76, -122, 152, 66); }, hc); path(() => g.rect(-76, -84, 152, 26), band); path(() => g.ellipse(0, -52, 128, 17, 0, 0, 7), hc); }
  if (hat == 3) { path(() => { g.moveTo(-88, -46); g.bezierCurveTo(-120, -118, -20, -150, 60, -118); g.bezierCurveTo(108, -98, 104, -58, 92, -46); g.quadraticCurveTo(0, -70, -88, -46); g.closePath(); }, hc); path(() => { g.moveTo(-60, -52); g.quadraticCurveTo(0, -72, 70, -50); g.quadraticCurveTo(112, -30, 116, -18); g.quadraticCurveTo(20, -44, -60, -52); g.closePath(); }, band); path(() => g.arc(4, -130, 9, 0, 7), band); }
  if (hat == 4) { path(() => { g.moveTo(-70, -60); g.lineTo(-78, -190); g.quadraticCurveTo(0, -204, 78, -190); g.lineTo(70, -60); g.closePath(); }, hc); path(() => { g.moveTo(-71, -62); g.lineTo(-73, -90); g.lineTo(73, -90); g.lineTo(71, -62); g.closePath(); }, band); path(() => { g.moveTo(-118, -68); g.quadraticCurveTo(0, -38, 118, -68); g.quadraticCurveTo(106, -42, 0, -32); g.quadraticCurveTo(-106, -42, -118, -68); g.closePath(); }, hc); }
  g.restore(); };
