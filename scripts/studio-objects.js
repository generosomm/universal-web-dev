// Sample objects for the photo studio, and the detail to aim for. Write your own file like this in the project,
// one entry for each real item, named like its picture (small letters, numbers, dashes):
//   'picture-name': [() => the object, { yaw, pitch, fill }]     yaw and pitch turn the camera, in radians; fill is 0 to 1
// Sizes are free: the camera fits itself to the object. y is up. Angles are in radians.
//   turned([[radius, height], ...], material)   an outline spun around: cans, bottles, bulbs, cups, screws, fruit
//   smooth([[radius, height], ...])             rounds that outline
//   rod(top radius, bottom radius, length, material)      ring(radius, thickness, material, arc)
//   block(width, height, depth, corner, material)         bent([[x, y, z], ...], radius, material)   cords, hoses, handles
//   cutout((s) => { s.moveTo(...); s.lineTo(...) }, depth, material)    a flat shape with thickness
//   put(part, x, y, z, turnX, turnY, turnZ)     group(part, part, ...)     solid(any THREE geometry, material)
//   mat, plastic, metal(colour, roughness)      mat(0xffffff, { map: wood() })    { map: printed(w, h, (c, w, h) => ...) } for labels
export default ({ mat, plastic, metal, put, group, turned, smooth, rod, ring, block, printed }) => ({
  'paint-can': [() => {
    const paper = printed(2048, 640, (c, w, h) => { c.fillStyle = '#f7f6f3'; c.fillRect(0, 0, w, h); c.fillStyle = '#d8432a'; c.fillRect(0, h * .6, w, h * .4); c.fillStyle = '#17171a'; for (const x of [330, 1354]) { c.font = '800 170px system-ui'; c.fillText('White', x, 220); c.font = '600 60px system-ui'; c.fillText('Latex paint, 4 L', x, 315); } });
    return group(rod(1, 1, 1.9, mat(0xffffff, { map: paper, roughness: .35, clearcoat: .4 })), turned([[0, -1.02], [1.02, -1.02], [1.05, -.99], [1.02, -.94], [1, -.94]], metal()),
      turned([[1, .94], [1.05, .98], [1.05, 1.03], [1, 1.06], [.93, 1.05], [.9, 1], [.86, 1], [.84, 1.04], [.78, 1.05], [.76, 1.01], [0, 1.01]], metal(0xd9dce1, .2)),
      put(ring(1.04, .025, metal(), Math.PI), 0, .6, 0, -.35), put(rod(.1, .1, .1, metal()), 1.02, .6, 0, 0, 0, Math.PI / 2), put(rod(.1, .1, .1, metal()), -1.02, .6, 0, 0, 0, Math.PI / 2));
  }, { yaw: 0, pitch: .4 }],
  'light-bulb': [() => {
    const thread = Array.from({ length: 91 }, (_, i) => [.27 + .022 * Math.sin(i / 90 * Math.PI * 10), -.62 + i / 180]);
    return put(group(turned(smooth([[.3, 0], [.31, .15], [.36, .35], [.5, .62], [.68, .92], [.76, 1.25], [.72, 1.55], [.56, 1.82], [.32, 1.98], [0, 2.04]]), mat(0xffffff, { roughness: .25, clearcoat: .6, emissive: 0xffe2b0, emissiveIntensity: .22 })), turned([[.27, -.12], [.33, -.08], [.34, 0], [.3, .04]], plastic(0xe9eaec)), turned(thread, metal(0xd8d9db, .22)), turned([[0, -.8], [.09, -.78], [.11, -.72], [.24, -.64], [.27, -.62]], plastic(0x1c1c1f))), 0, 0, 0, 0, 0, -1.12);
  }, { yaw: -.35, pitch: .42 }],
  'wood-screws': [() => {
    const brass = metal(0xd9ae55, .24), slot = mat(0x2d230f, { roughness: .8 }), body = [[0, 0], [.02, .06]];
    for (let i = 0; i <= 260; i++) { const t = i / 260; body.push([.09 * Math.min(1, t * 5) + .045 * Math.min(1, t * 6) * Math.max(0, Math.sin(t * Math.PI * 30)), .06 + t * 1.75]); }
    body.push([.1, 1.86], [.1, 2.1], [.27, 2.28], [.27, 2.32], [.24, 2.33], [0, 2.33]);
    const screw = () => group(turned(body, brass), put(block(.26, .02, .055, .008, slot), 0, 2.332, 0), put(block(.055, .02, .26, .008, slot), 0, 2.332, 0));
    return group(...[[0, 0, .2, 1.5], [.75, .12, 1, 1.45], [-.7, .1, -.55, 1.48], [.15, .62, 2.3, 1.42]].map(([x, y, turn, tip]) => { const g = group(put(screw(), 0, -1.15, 0)); g.rotation.order = 'YXZ'; return put(g, x, y, 0, tip, turn, 0); }));
  }, { yaw: -.2, pitch: .75 }],
  'pipe-elbow': [() => {
    const white = plastic(0xf2f4f6), end = () => turned([[.3, -.1], [.3, .5], [.45, .5], [.48, .47], [.48, .02], [.4, -.06], [.34, -.1]], white);
    return group(ring(.75, .36, white, Math.PI / 2), put(end(), .75, 0, 0, 0, 0, Math.PI), put(end(), 0, .75, 0, 0, 0, Math.PI / 2));
  }, { yaw: -.75, pitch: .3 }],
});
