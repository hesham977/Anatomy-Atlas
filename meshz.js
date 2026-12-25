// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
// Unpacks the compact mesh files. Triangles walk over the edges they share; every new vertex is predicted from the triangle beside it,
// so only small corrections are stored. The result has the plain layout that the manifest describes (po, no, io, co, fa).
const uz = (v) => (v >>> 1) ^ -(v & 1);
export function unpack(ab, parts, raw) {
  const u = new Uint8Array(ab), dv = new DataView(ab), ns = dv.getUint32(0, true), S = []; let o = 4 + 4 * ns;
  for (let i = 0; i < ns; i++) { const n = dv.getUint32(4 + 4 * i, true); S.push(u.subarray(o, o + n)); o += n; }
  const [code, ex, l0, l1, l2, h0, h1, h2, n0, n1, n2, cav, fa, f0, f1, f2, g0, g1, g2, ten] = S, L = [l0, l1, l2], H = [h0, h1, h2], NR = [n0, n1, n2], FL = [f0, f1, f2], FH = [g0, g1, g2];
  const out = new ArrayBuffer(raw), fibs = new Map(); let ic = 0, ie = 0, iv = 0, ico = 0, ifa = 0, ifb = 0;
  const ea = new Int32Array(16), eb = new Int32Array(16), ec = new Int32Array(16), vf = new Int32Array(16);
  for (const p of parts) {
    const n = p.vc, nt = p.ic / 3, I = p.i2 ? new Uint16Array(out, p.io, p.ic) : new Uint32Array(out, p.io, p.ic), Q = new Uint16Array(out, p.po, n * 3), N = new Int8Array(out, p.no, n * 3), A = new Int32Array(n), B = new Int32Array(n).fill(-1), C = new Int32Array(n);
    let next = 0, eh = 0, vh = 0, k = 0; const E0 = ie;
    const vi = () => { let r = 0, s = 0, b; do { b = ex[ie++]; r |= (b & 127) << s; s += 7; } while (b & 128); return r; };
    const pe = (a, b, c) => { const j = eh++ & 15; ea[j] = a; eb[j] = b; ec[j] = c; };
    for (let t = 0; t < nt; t++) {
      const c = code[ic++];
      if (c === 0xf0) {
        const v = [0, 0, 0], last = next - 1;
        for (let q = 0; q < 3; q++) { const d = vi(); if (!d) { A[next] = q ? v[q - 1] : last; v[q] = next++; } else v[q] = next - d; vf[vh++ & 15] = v[q]; I[k++] = v[q]; }
        pe(v[0], v[1], v[2]); pe(v[1], v[2], v[0]); pe(v[2], v[0], v[1]); continue;
      }
      const j = (eh - 1 - (c >> 4)) & 15, a = eb[j], b = ea[j], w = ec[j], lo = c & 15; let v;
      if (lo === 0) { A[next] = a; B[next] = b; C[next] = w; v = next++; vf[vh++ & 15] = v; } else if (lo < 15) v = vf[(vh - lo) & 15]; else { v = next - vi(); vf[vh++ & 15] = v; }
      I[k++] = a; I[k++] = b; I[k++] = v; pe(b, v, a); pe(v, a, b);
    }
    ie = E0 + p.nx;
    const sh = p.sh, T = new Int32Array(n);
    for (let d = 0; d < 3; d++) { const lo = L[d], hi = H[d]; for (let i = 0; i < n; i++) { const a = A[i], b = B[i], pr = b >= 0 ? T[a] + T[b] - T[C[i]] : a >= 0 ? T[a] : 0; T[i] = (pr + uz(lo[iv + i] | (hi[iv + i] << 8))) & 65535; Q[i * 3 + d] = T[i] << sh; } }
    // smooth normals from the shape, plus the stored correction
    const sx = p.qb[3] - p.qb[0], sy = p.qb[4] - p.qb[1], sz = p.qb[5] - p.qb[2], M = new Float64Array(n * 3);
    for (let i = 0; i < p.ic; i += 3) {
      const a = I[i] * 3, b = I[i + 1] * 3, c = I[i + 2] * 3, x = Q[a] * sx, y = Q[a + 1] * sy, z = Q[a + 2] * sz, ux = Q[b] * sx - x, uy = Q[b + 1] * sy - y, uz_ = Q[b + 2] * sz - z, vx = Q[c] * sx - x, vy = Q[c + 1] * sy - y, vz = Q[c + 2] * sz - z;
      const nx = uy * vz - uz_ * vy, ny = uz_ * vx - ux * vz, nz = ux * vy - uy * vx; M[a] += nx; M[a + 1] += ny; M[a + 2] += nz; M[b] += nx; M[b + 1] += ny; M[b + 2] += nz; M[c] += nx; M[c + 1] += ny; M[c + 2] += nz;
    }
    for (let i = 0; i < n; i++) { const q = i * 3, l = Math.hypot(M[q], M[q + 1], M[q + 2]) || 1; for (let d = 0; d < 3; d++) N[q + d] = Math.floor(M[q + d] / l * 127 + 0.5) + uz(NR[d][iv + i]); }
    iv += n;
    if (p.co) { const c = new Uint8Array(out, p.co, n); for (let i = 0; i < n; i++) { const a = A[i], b = B[i]; c[i] = (b >= 0 ? (c[a] + c[b]) >> 1 : a >= 0 ? c[a] : 0) + uz(cav[ico + i]); } ico += n; }
    if (p.fa) { new Uint8Array(out, p.fa, n).set(fa.subarray(ifa, ifa + n)); ifa += n; }
    if (p.fb) {
      const F = new Float32Array(n * 3), W = new Uint8Array(n);
      for (let d = 0; d < 3; d++) { const lo = FL[d], hi = FH[d], m0 = p.fb[d]; for (let i = 0; i < n; i++) { const a = A[i], b = B[i], pr = b >= 0 ? T[a] + T[b] - T[C[i]] : a >= 0 ? T[a] : 0; T[i] = (pr + uz(lo[ifb + i] | (hi[ifb + i] << 8))) & 65535; F[i * 3 + d] = m0 + T[i] * 2e-4; } }
      for (let i = 0; i < n; i++) W[i] = ten[ifb + i] * 17; ifb += n; fibs.set(p.id, [F, W]);
    }
  }
  return { buf: out, fibs };
}
