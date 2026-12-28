"""spring.py OUT.json : the harmonic approximation of forgetting, in two weights, checked against its closed forms.
Old loss (Wikipedia text) near its minimum:    L_old(D) = 1/2 D^T H D            (H: Hessian, one direction of small curvature 'soft' and one of large curvature 'stiff')
New loss (the questions):                     L_new(D) = 1/2 (D - D_n)^T K (D - D_n)
Three ways, each by plain gradient descent from D = 0 (the old weights), the same step size and number of steps:
  lesson       : descends L_new alone           -> ends at D_n; the old loss increases by 1/2 D_n^T H D_n
  replay       : descends L_new + L_old         -> ends at D* = (H + K)^-1 K D_n  (balance of the two forces)
  constant g   : descends g^T D + L_old         -> ends at D* = -H^-1 g          (a constant force and a restoring force: Hooke's law)
The numerical end points are compared with the formulas; the differences are printed and stored."""
import json, sys, numpy as np
a = np.deg2rad(30); R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
h_soft, h_stiff = 1.0, 25.0; H = R @ np.diag([h_soft, h_stiff]) @ R.T          # soft direction R[:,0], stiff direction R[:,1]
K = np.eye(2); Dn = np.array([2.0, 1.5]); g = -0.7 * (R[:, 0] + R[:, 1])          # the constant force -g is equal along the soft and the stiff direction
eta, steps = 0.02, 4000


def descend(grad, D0=np.zeros(2)):
    D = D0.copy(); path = [D.copy()]
    for k in range(steps):
        D = D - eta * grad(D)
        if k % 40 == 0: path.append(D.copy())
    path.append(D.copy()); return D, np.array(path)


old = lambda D: 0.5 * D @ H @ D; new = lambda D: 0.5 * (D - Dn) @ K @ (D - Dn)
D1, P1 = descend(lambda D: K @ (D - Dn))
D2, P2 = descend(lambda D: K @ (D - Dn) + H @ D); D2f = np.linalg.solve(H + K, K @ Dn)
D3, P3 = descend(lambda D: g + H @ D); D3f = -np.linalg.solve(H, g)
soft = lambda D: float(D @ R[:, 0]); stiff = lambda D: float(D @ R[:, 1])
O = dict(H=H.tolist(), h_soft=h_soft, h_stiff=h_stiff, angle_deg=30, K=K.tolist(), Dn=Dn.tolist(), g=g.tolist(), eta=eta, steps=steps,
         lesson=dict(end=D1.tolist(), old=old(D1), new=new(D1), soft=soft(D1), stiff=stiff(D1), path=P1.tolist(), err=float(abs(D1 - Dn).max())),
         replay=dict(end=D2.tolist(), formula=D2f.tolist(), old=old(D2), new=new(D2), soft=soft(D2), stiff=stiff(D2), path=P2.tolist(), err=float(abs(D2 - D2f).max())),
         hooke=dict(end=D3.tolist(), formula=D3f.tolist(), soft=soft(D3), stiff=stiff(D3), err=float(abs(D3 - D3f).max()),
                    ratio=abs(soft(D3) / stiff(D3)), ratio_formula=abs((g @ R[:, 0]) / h_soft / ((g @ R[:, 1]) / h_stiff))))
json.dump(O, open(sys.argv[1], 'w'), indent=1)
print('new loss only: end', D1.round(4), ' old loss %.3f  new loss %.2e' % (old(D1), new(D1)))
print('replay      : end', D2.round(4), ' formula', D2f.round(4), ' |diff| %.1e  old %.3f new %.3f' % (O['replay']['err'], old(D2), new(D2)))
print('Hooke       : end', D3.round(4), ' formula', D3f.round(4), ' |diff| %.1e  soft/stiff move %.1f (formula %.1f)' % (O['hooke']['err'], O['hooke']['ratio'], O['hooke']['ratio_formula']))
