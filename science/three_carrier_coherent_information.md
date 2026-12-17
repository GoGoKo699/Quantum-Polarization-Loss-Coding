# Optimized coherent information with three carriers

The [three-carrier channel reduction](three_carrier_capacity.md) removes the unknown axes and gives a single logical qubit with labeled quantum and classical branches. Its exact one-letter coherent-information optimum is a scalar optimization even when the channel is not degradable. A biased logical input certifies strictly positive rates at unequal transmissivities where the maximally mixed input gives none. Correlated inputs across two such blocks can improve further.

The physical model is unchanged: the squared transmissivities are fixed parameters, the axes are common within each group of three carriers and can change arbitrarily between groups, and every labeled outcome and transmitted carrier counts. Local operations are ideal. Throughout this account, a one-letter coherent-information value is per three physical carriers; a two-letter value is per six. A positive value certifies a rate by the quantum coding theorem. A zero one-letter optimum does not imply zero regularized capacity.

## Exact one-letter optimization

For squared transmissivities $`x,y`$ in the interior of the unit square, use the parameters of the [flagged qubit channel](three_carrier_capacity.md#the-flagged-qubit-channel):

```math
\begin{aligned}
a&=1-x,\qquad b=1-y,\\
p&=xy(x+y)/2,\qquad e=ab(a+b)/2,\\
u&=ab(x+y)/2,\qquad v=xy(a+b)/2,\\
\Delta&=(x-y)^2/3,\qquad m=u+\Delta/2.
\end{aligned}
```

The three logical pair-singlet projectors $`P_i`$ are rank one, real in the multiplicity basis, and sum to $`3I/2`$. Their Bloch vectors form a planar trine. Let

```math
\begin{aligned}
M_i&=uP_i+(u+\Delta)(I-P_i),\\
\kappa&=\frac{u(u+\Delta)}{m^2},\\
G(t)&=h_2\!\left(\frac{1-\sqrt{1-t}}2\right),
\end{aligned}
```

where $`h_2`$ is binary entropy and $`0\le t\le 1`$. Then the optimized one-letter coherent information is

```math
Q^{(1)}_3=\max_{0\le t\le 1}\left[(p-e)G(t)-3mG(\kappa t)\right].
```

The corresponding achievable rate per physical carrier is $`Q^{(1)}_3/3`$. If the input has determinant $`t/4`$, an attaining orientation is

```math
\rho=\frac{I\pm\sqrt{1-t}\,Y}{2},
```

where $`Y`$ is the logical Pauli matrix perpendicular to the trine plane. The statement includes pure and maximally mixed inputs.

**Proof.** Every pair of corresponding flags has equal probability on Bob's output and the complementary output. The common classical entropies therefore cancel. The all-survivor and no-survivor logical branches contribute with weights $`p`$ and $`e`$. For each one-survivor branch the complement receives $`F_i\rho F_i`$, where $`F_i=\sqrt{M_i}`$. The two-survivor outcomes are shared rank-one spin tags. Thus the exact difference of the output entropies is

```math
I_c(\rho)=(p-e)S(\rho)
 -\sum_{i=1}^{3} w_i S(F_i\rho F_i/w_i),
 \qquad w_i=\operatorname{Tr}(M_i\rho).
```

There is no conditioning on transmission success; the terms already carry their own branch weights. The determinant of every unnormalized filtered state is $`d=u(u+\Delta)\det\rho`$, and the sum of their traces is $`3m`$.

For fixed determinant $`d>0`$, define the entropy contribution of a positive two-by-two matrix of trace $`w`$ by

```math
H(w,d)=w h_2\!\left(\frac{1-\sqrt{1-4d/w^2}}2\right).
```

It is convex in its trace on $`w\ge 2\sqrt d`$. To see this, put $`s=\sqrt{1-4d/w^2}`$. Differentiation gives

```math
\frac{\partial^2 H}{\partial w^2}
 =\frac{\operatorname{atanh}s-s}{s^2\ln 2}\,\frac{ds}{dw},
 \qquad \frac{ds}{dw}=\frac{1-s^2}{sw}.
```

Both factors are nonnegative, with the boundary understood by continuity. Jensen's inequality now bounds the sum of the three entropy terms below by $`3H(m,d)`$. At every fixed determinant, the logical $`Y`$ orientation has $`\operatorname{Tr}(P_i\rho)=1/2`$ for each real projector, so all three traces are $`m`$ and Jensen is attained. The entropy of the input is $`G(t)`$ for $`t=4\det\rho`$. In the pure-input case each entropy contribution is zero directly. This proves the scalar optimization without assuming concavity of coherent information for a nondegradable channel. No approximation to the input orientation is needed.

## Exact one-letter positivity threshold

The function $`G`$ is increasing and strictly concave on the interior, with $`G(0)=0`$. Indeed,

```math
G'(t)=\frac{\operatorname{atanh}\sqrt{1-t}}{2\sqrt{1-t}\ln 2}
```

is positive and decreasing. For $`0\lt\kappa\le 1`$, concavity implies $`G(\kappa t)\ge\kappa G(t)`$. The small-$`t`$ expansion gives

```math
G(t)=\frac{t}{4\ln 2}\ln\frac{4\mathrm e}{t}
       +O\!\left(t^2\ln(1/t)\right),
 \qquad \lim_{t\downarrow0}\frac{G(\kappa t)}{G(t)}=\kappa.
```

It follows that the optimized one-letter coherent information is positive **if and only if**

```math
p> e+3m\kappa=e+\frac{3u(u+\Delta)}m.
```

At or below this threshold every input has nonpositive coherent information and a pure input gives zero. Above it a sufficiently biased state with the optimal orientation has positive coherent information.

For strict anisotropy in the interior, the thresholds are ordered:

```math
e+3u < e+3m\kappa < e+3mG(\kappa) < e+3m.
```

The first and last are the inherited antidegradability and degradability thresholds. The third is the positivity threshold for the maximally mixed input. These are thresholds for different statements; the second is not a capacity-zero converse outside the antidegradable region. At equal loss all four coincide, recovering the exact isotropic three-carrier rate. The existing degradable-region capacity formula also follows from the mixed-input optimum there.

At $`(x,y)=(0.963,0.218)`$ the weights are as follows.

| Quantity | Value |
|---|---:|
| All-survivor weight | 0.123966027 |
| Antidegradability threshold | 0.063105054 |
| Optimized one-letter threshold | 0.106370503 |
| Maximally mixed positivity threshold | 0.141686749 |
| Degradability threshold | 0.340617554 |

The maximally mixed coherent information is about -0.00590691 qubits per physical carrier. The logical $`Y`$ input with eigenvalues 0.999 and 0.001 instead gives about 0.0000104952 qubits per carrier. This is a small positive rate with only three-carrier coherence and independent unknown axes between blocks, not a rate advantage over the four-carrier protocol.

### Rate onset

Write $`B=3m`$ and $`\delta=p-e-B\kappa`$. As $`\delta\downarrow 0`$ from above, with $`\kappa`$ in a compact subset of the strict anisotropic interval and $`B`$ bounded above and away from zero, the exact one-letter optimum obeys

```math
\begin{aligned}
t_*&=4\exp\!\left[-\frac{B\kappa\ln(1/\kappa)}{\delta}\right](1+o(1)),\\
Q^{(1)}_3&=\frac{\delta}{\ln 2}
  \exp\!\left[-\frac{B\kappa\ln(1/\kappa)}{\delta}\right](1+o(1)).
\end{aligned}
```

Here $`t_*`$ is any maximizing input determinant parameter. To prove the expansion, strict concavity at fixed nonzero $`t`$ first forces every optimizer to tend to zero. It is interior for sufficiently small positive $`\delta`$, since the optimum is positive. The objective, denoted by $`f`$, satisfies

```math
\begin{aligned}
f(t)&=\frac{t}{4\ln2}
\left[\delta\ln(4\mathrm e/t)+B\kappa\ln\kappa\right]
 +O(t^2\ln(1/t)),\\
f'(t)&=\frac{\delta\ln(4/t)+B\kappa\ln\kappa}{4\ln2}
 +O(t\ln(1/t)).
\end{aligned}
```

Stationarity first gives exponential smallness of the optimizer, then the remainder divided by $`\delta`$ vanishes. Substitution yields the displayed asymptotics. This is an essential-singularity onset for the optimized one-letter achievable rate, not necessarily for the regularized capacity. The approach to the isotropic limit is excluded.

## Two-letter superadditivity

A two-letter logical input gives a strict improvement over the exact one-letter optimum at the fixed spectrum $`(x,y)=(9/10,19/50)`$. Use the logical $`Y`$ basis, with kets $`|0\rangle=|+Y\rangle`$ and $`|1\rangle=|-Y\rangle`$. Prepare

```math
\begin{aligned}
\tau&=263/10000,\qquad |W\rangle=(|01\rangle+|10\rangle)/\sqrt2,\\
\rho_2&=(1-\tau)^2|00\rangle\langle00|\\
 &\quad+2\tau(1-\tau)|W\rangle\langle W|
   +\tau^2|11\rangle\langle11|.
\end{aligned}
```

Encode each logical qubit separately into its own three-carrier spin-half multiplicity with mixed gauge, and apply the fixed decoder independently to each group. The unknown input and output axes can change between the groups. This is a two-letter input on the same decoded channel, consuming six physical carriers with coherence length three, **not** one block requiring common axes across six carriers.

The certified bounds in coherent-information qubits per two logical blocks are

```math
\begin{aligned}
2Q^{(1)}_3&<0.000898464830,\\
I_c(\rho_2,\mathcal N^{\otimes2})&>0.001111525226,\\
I_c(\rho_2,\mathcal N^{\otimes2})-2Q^{(1)}_3&>0.000213060396.
\end{aligned}
```

Here $`\mathcal N`$ is precisely the three-carrier decoded logical channel. Dividing by six gives a certified per-carrier improvement of more than 0.00003551006 qubits per physical carrier over every single-letter code's coherent-information rate. The correlated input certifies superadditivity, not the full two-letter optimum.

### Finite certificate

The [exact-arithmetic verifier](../verification/certify_polarization_superadditivity.py) obtains the first bound over the full continuous input domain, not a sampled maximum. For each grid interval $`[i/N,(i+1)/N]`$, use monotonicity of $`G`$ to bound the objective above by

```math
(p-e)G((i+1)/N)-3mG(\kappa i/N),
\qquad N=4096.
```

The maximum of these interval upper bounds is an upper bound on every one-letter input.

The two-letter entropy calculation uses the planar trine in the logical $`Y`$ basis; put $`\omega=(-1+i\sqrt3)/2`$ and write

```math
P_j=\frac12
\begin{pmatrix}1&\omega^j\\\omega^{-j}&1\end{pmatrix},
\qquad j=0,1,2.
```

The local effects are $`pI`$ for Bob's quantum branch, $`eI,M_j`$ for the complement's quantum branches, and $`vP_j,(v+\Delta)(I-P_j)`$ for shared classical outcomes. Their exact tensor products give all two-letter flag probabilities and conditional filters. For each party, first trace away the other slots with the corresponding effects. If $`R`$ is the resulting unnormalized matrix and $`D_{\mathrm{eff}}`$ the product effect on the retained quantum slots, the actual output spectrum is that of $`D_{\mathrm{eff}}^{1/2}R D_{\mathrm{eff}}^{1/2}`$. Since these quantum-branch effects are positive definite in the stated example, this sandwich is similar to $`D_{\mathrm{eff}}R`$. Its characteristic polynomial therefore avoids square roots of the effect eigenvalues.

All entries are in $`\mathbb Q(i\sqrt3)`$; the power traces are real and hence rational. Newton's identities give rational characteristic polynomials, and exact rational root intervals enclose every nonnegative eigenvalue with its multiplicity. The direct-sum output entropies, including the scalar flags, use outward-rounded logarithms and arithmetic. This yields the certified bounds above. The [verification guide](../verification/README.md) supplies reproducible commands and scope.

The W-state modification is inherited from [Filippov's calibrated polarization-loss construction](../references/RELATED_WORK.md#one-and-two-letter-coherent-information). The consequence here concerns a different decoded multibranch channel: the three noncommuting loss-mask filters arise after an encoder and receiver have removed the unknown polarization axes.

## Scope of the remaining gap

Antidegradability gives zero regularized capacity at and below its threshold. The exact positive one-letter region above the second threshold gives positive regularized capacity. The intermediate nonantidegradable region where the one-letter optimum is zero remains open for unrestricted outer codes. The superadditivity example is in the already positive one-letter region; it establishes neither a positive rate below the one-letter threshold nor a characterization of the regularized capacity. The theorem also does not shorten the coherence requirement to fewer than three carriers or establish a practical outer encoder.
