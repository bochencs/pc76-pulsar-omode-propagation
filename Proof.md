# Fast-branch continuation over a closed frequency band

**Claim.** Every $w=\omega/\omega_{p0}\in[0.052940,0.080000]$ in the model of
PC-000076, `tests/verifier/statement.md`, has an outward fast O ray reaching
$R=10$ with $n^2\sin^2\delta/(2\sqrt\alpha)>1$ there.

## Root selection

Let $x=\tan\phi$, $y=\tan\delta$, $C=(1+y^2)^{-1/2}$, $u=nC$,
$\beta=\sqrt{1-100^{-2}}$, $\alpha=(100^3 w^2 R^3)^{-1}$. Throughout the
band $100^{-4}<\alpha<1$. The dispersion function is

$$F(n)=1-n^2-\alpha\frac{1-u^2}{(1-\beta u)^2}.$$

It is positive at zero. For $u<\beta$, its derivative with respect to $n$
is $-2n-2\alpha C(\beta-u)/(1-\beta u)^3<0$. If $u\ge\beta$ and $n<1$,
then $\alpha/(1-\beta u)^2>1$ and $1-u^2\ge1-n^2$, so $F<0$. If $C\le\beta$,
then $F(1)<0$ instead. This also distinguishes the interior root from the
extraneous boundary choice $n=1$ at parallel launch. The interior root is
simple, unique and has $u<\beta$. Implicit differentiation gives $n$ decreasing
in $\alpha$ and nondecreasing in $y\ge0$.

For $d=1-n$, $T=d(2-d)$ and $D=1-\beta C+\beta Cd$, the checker brackets
the root of

$$T(D^2-\alpha C^2)-\alpha\sin^2\delta=0.$$

This is $D^2 F$ with $D>0$. Bisection only proposes the two trial values;
interval signs at both endpoints and monotonicity in the parameters enclose
$d$ over the rectangle. In particular there is no identification of adjacent
branches by closeness of numerical roots.

## Flow and invariant bounds

Write $K=\alpha(\beta-u)/(uD^3)>0$, $P=1+xy/2+K$,
$\kappa=1+2(1+x^2)/(4+x^2)$, and $s=x/2-y$. The equations used are

$$
x'=\frac{(1+x^2)(s+Kx/2)}{RP},\qquad
y'=\frac{(1+y^2)[\kappa(1+KC^2)+3T/(2n^2)]s}{RP}.
$$

For stable evaluation use $\alpha/D^2=T/[T+(1-T)\sin^2\delta]$ and
$(\beta-u)/D=1-(1-\beta)(1+u)/D$. From $(x,y)=(\tan 0.04,0)$ the wedge
$0\le y\le x/2$ is invariant: $y'>0$ on its lower face, and $y'=0<x'/2$
on its upper face. Thus $P>0$ and $x$ increases. Moreover

$$\frac{d}{dR}\log\sin\phi=\frac{x'}{x(1+x^2)}\le\frac{1}{2R}.$$

Consequently $\sin\phi\le\sqrt R\sin(0.04)$, giving $x<0.13$ and
$y<0.065$ through $R=10$. Intersecting with these bounds is valid even
when a trial tube extends past an invariant face.

## Continuous transport

For each closed frequency interval the verifier uses 682 equal steps of
length $h=9/682$. With incoming box $V$ and right-hand side $f$, a tube $B$
must contain $V+[0,h]f([R_i,R_i+h],B)$ strictly at every non-invariant face
after clipping. The first-exit argument therefore encloses the exact ray
throughout the cell. All derivative evaluations use the full frequency cell.

To propagate a coordinate, let $[a,b]$ bound its speed on the tube. A lower
comparison line through its incoming lower bound, with slope in $[a,b]$,
lies in the moving strip formed from that bound plus $[0,h][a,b]$. Keeping
the other coordinate in the full tube, the checker bounds the derivative
from below there, subtracts a strict padding and takes the maximum with $a$.
A first downward crossing of the resulting line is impossible, either by
the global bound $a$ or by the strict face inequality. The upper face uses
the reversed comparison. This tightens the endpoint box without assuming
that the two uncertain coordinates vary independently along a ray.

## Endpoint bounds

The verified lower endpoints of $n^2\sin^2\delta/(2\sqrt\alpha)$ at $R=10$,
rounded down, are:

| Closed frequency interval (ppm) | Lower bound |
|---|---:|
| 52940–53793 | 1.00001792616944 |
| 53793–57980 | 1.00000761302510 |
| 57980–80000 | 1.00000276726722 |

The intervals meet at their endpoints and occupy $3\cdot682=2046$ of the
2048 allowed rectangles. All three bounds exceed one. The minimum rounded
down to whole ppm is 1000002. This proves the claim over the union, without
interpolating between sampled rays. No assertion of a sharp monochromatic
threshold or a globally optimal partition follows from this construction.
