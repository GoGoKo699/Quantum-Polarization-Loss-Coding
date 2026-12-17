# Three carriers with unknown polarization axes

Three slots are the shortest block that can transmit quantum information without a polarization reference. Its capacity has a higher transmission threshold than the four-slot spin-zero scheme. For equal transmissivities $`x=y=t`$, the exact orientation-independent rate per physical carrier is

```math
Q_3(t,t)=\frac{1}{3}\max\{0,3t^2-t^3-1\}.
```

The positive-rate threshold is $`t_*=0.6527036447\ldots`$, the root of $`3t^2-t^3=1`$ in $`(0,1)`$. The [four-carrier singlet scheme](capacity.md#the-four-carrier-code) is already positive for $`t>1/2`$. The three-carrier rate is higher per carrier when $`t>0.9032219662\ldots`$, the root of $`8t^3-6t^2-1=0`$ above $`t_*`$. The proof below also gives an exact reduction to a single flagged qubit channel for unequal transmissivities, its degradability and antidegradability thresholds in the interior, and its exact rate in the degradable region. The channel and code have the [same access and error criterion](model.md) as the four-slot result. The [optimized coherent-information theorem](three_carrier_coherent_information.md) determines the exact one-letter optimum and its positivity region in the remaining unequal-loss regime, and certifies a strict two-letter improvement. The receiver retains the labeled masks on every trial.

## Reduction to the multiplicity qubit

Average independently over Haar input and output rotations in each block. Uniform performance over the deterministic axis sequences implies performance on the averaged memoryless channel. The input twirl removes coherence between total spins and replaces each spin register with a maximally mixed register. The $`j=3/2`$ sector has one-dimensional multiplicity. The $`j=1/2`$ sector has spin gauge dimension two and logical multiplicity dimension two. The compression to the direct sum of these multiplicity registers has a channel right inverse that prepares the appropriate maximally mixed gauge. The averaged channel factors through this compression.

For an upper bound, give Bob a copy of the input sector label along with his ordinary output. Use a Stinespring representation that copies the label to the environment as well. For any number of blocks the coherent information of this extension is an average over the sector strings. Within a sector string the $`j=3/2`$ factors contribute fixed states, with equal Bob and environment entropies. The remaining factors are uses of the $`j=1/2`$ channel. For a fixed block count $`m`$, the maximum coherent information is at most that of $`m`$ uses of the multiplicity qubit alone. A shorter string's optimum is bounded by this quantity because pure product inputs on extra uses contribute zero coherent information. The regularized coding theorem therefore upper bounds the robust block capacity by that of the multiplicity qubit channel.

For achievability, prepare the $`j=1/2`$ sector with maximally mixed gauge, which is invariant under every allowed input rotation. For each survivor mask perform a Schur transform, discard the spin gauge, and retain the multiplicity and spin label. The output rotation acts only on the discarded gauge. This fixed encoder and receiver induce exactly the same multiplicity qubit channel for every allowed axis sequence. Their gauge preparations and discarded registers are local. An ordinary entanglement transmission code for this channel thus works uniformly. The capacity of the multiplicity qubit channel, divided by three, equals the unrestricted robust rate for three slots. For one or two slots every input-twirl multiplicity has dimension one, so the averaged channel is entanglement breaking and the robust capacity is zero.

## The flagged qubit channel

Write $`a=1-x`$, $`b=1-y`$, and define

```math
\begin{aligned}
p&=xy(x+y)/2, & e&=ab(a+b)/2,\\
u&=ab(x+y)/2, & v&=xy(a+b)/2, & \Delta&=(x-y)^2/3.
\end{aligned}
```

Let $`P_i`$ be the singlet projector in the logical qubit for the pair complementary to slot $`i`$. Let $`P_i^{\mathrm{t}}=I-P_i`$. In the multiplicity representation the pair transposition acts as $`I-2P_i`$. The three transpositions are conjugates, with trace zero, and their sum is central in the irreducible representation. Hence $`\sum_i P_i=\sum_i P_i^{\mathrm{t}}=3I/2`$. For exactly one survivor $`i`$ put $`M_i=uP_i+(u+\Delta)P_i^{\mathrm{t}}`$ and $`F_i=\sqrt{M_i}`$. The following table gives the unnormalized maps. Each distinct output label occupies an orthogonal summand.

| Native survival event | Bob | Complement |
| --- | --- | --- |
| All survive | $`p\rho`$ | Scalar $`p\mathrm{Tr}\rho`$ |
| None survive | Scalar $`e\mathrm{Tr}\rho`$ | $`e\rho`$ |
| Only slot $`i`$ survives | Scalar $`\mathrm{Tr}(M_i\rho)`$ | $`F_i\rho F_i`$ |
| All but slot $`i`$ survive | Classical outcome with effects $`vP_i,(v+\Delta)P_i^{\mathrm{t}}`$ | Same classical outcome |

For all survivors the collective filter on the spin-half gauge is $`(\det D)D`$, so its squared norm averaged over the gauge is $`p`$. For no survivors replace $`D`$ by $`\mathrm{diag}(\sqrt a,\sqrt b)`$ to obtain $`e`$. For the two-survivor branch, coupling the surviving pair first gives two logical basis states. The pair singlet contributes $`xy`$ in probability and the remaining spin-half loss contributes $`(a+b)/2`$, giving $`v`$. In the pair-triplet logical state the squared Clebsch–Gordan weights after averaging the two gauges are $`1/3,1/6,1/6,1/3`$. Its probability is $`(x^2 b+y^2 a)/3+xy(a+b)/6=v+\Delta`$. Coupling the lost pair first swaps transmission and loss and gives $`u,u+\Delta`$ for the one-survivor mask. The receiver twirl removes spin coherence, so two surviving slots return only the pair-spin outcome. One surviving slot carries no multiplicity and returns only the mask.

The complementary column is for this decoded channel. It follows by choosing complementary copies of the mask and of each rank-one measurement outcome, using a one-operator Stinespring map for each scalar branch and the identity branch. This choice is sufficient for capacity and need not equal the raw inaccessible photon environment. One checks trace preservation using $`p+e+3(u+v+\Delta)=1`$.

## Exact rate and zero-capacity regions

Set $`q=e+3(u+\Delta/2)`$, the total weight of Bob's scalar branches on every input. For $`0\lt x,y\lt 1`$ the multiplicity channel is degradable exactly when $`p\ge q`$, and antidegradable exactly when $`p\le e+3u`$.

For degradation, use the all-survivor qubit to synthesize the complementary quantum branches with subchannel Kraus operators $`\sqrt{e/p}\,I`$ and $`F_i/\sqrt{p}`$. Their combined effect is $`qI/p`$. Send their unused probability and Bob's scalar branches to the complementary all-survivor scalar output. Copy the two-survivor outcomes. Conversely, each complementary quantum target branch has rank-one Choi operator with entangled support, since $`e\gt 0`$ and every $`F_i`$ is invertible in the interior. Positive contributions from Bob's classical branches cannot have this support. All the target effects therefore have to come from his $`pI`$ effect and satisfy $`q\le p`$.

For antidegradation, Eve can probabilistically invert each $`F_i`$ with scaled inverse $`\sqrt{s_i}F_i^{-1}`$, for $`0\le s_i\le u`$. Eve can similarly contribute any $`s_0\le e`$ from the no-survivor identity branch. Choose the successes to sum to $`p`$ and produce Bob's all-survivor qubit. On failure keep the corresponding mask, with its effect reduced by $`s_i I`$. Allocate Eve's all-survivor scalar branch of weight $`p`$ across the masks to restore exactly the depleted effects. The two-survivor records pass through. Conversely the target all-survivor qubit has a rank-one entangled Choi operator. Each nonzero contribution from Eve must be proportional to the identity channel, so the one-survivor contributions cannot exceed $`\lambda_{\min}(M_i)=u`$ and the no-survivor contribution cannot exceed $`e`$. Eve's classical branches cannot contribute. This gives the other direction. At $`x=y=t=0`$ or $`1`$, the formula follows directly from the erasure or identity channel. The strict anisotropic classification above is stated in the interior.

In the degradable region coherent information is concave in the input and capacity is single-letter. Permuting slots acts irreducibly on the logical qubit and permutes the physical flags, so the maximally mixed logical input maximizes coherent information. Entropies from the two-survivor classical records cancel, giving

```math
Q_3(x,y)=\frac{1}{3}\left[p-e-3(u+\Delta/2)h_2\!\left(\frac{u}{2u+\Delta}\right)\right]\qquad(p\ge q).
```

The quantity is zero whenever $`p\le e+3u`$ by antidegradability. In the intervening parameter band this is the coherent information of the maximally mixed input, not necessarily the optimum. The [exact one-letter optimization](three_carrier_coherent_information.md#exact-one-letter-optimization) shows when a biased input can give a positive rate despite that mixed-input value being nonpositive. It also gives an exact one-letter zero region. The regularized capacity is not determined there: the [certified two-letter example](three_carrier_coherent_information.md#two-letter-superadditivity) proves that one-letter coherent information is not additive in general for this decoded channel. At equal transmissivity $`\Delta=0`$, the two thresholds meet, $`p=t^3`$ and $`q=(1-t)^3+3t(1-t)^2`$. On every input each two-survivor branch yields a shared rank-one measurement, so those branches carry neither positive nor negative coherent information. This explains the threshold shift: only three survivors transmit the qubit, but Bob needs to outweigh the events with at most one survivor rather than every event with a loss.

## Relation to established results

Bartlett, Rudolph and Spekkens establish rotation-invariant communication through multiplicity spaces. Migdał and Banaszek show exact single-particle-loss correction for a four-carrier decoherence-free code. Filippov studies state-dependent losses with a prescribed one-carrier filter. The result here counts all three-slot survival events in the unknown common-axis model and uses their decoded quantum or classical character to determine the capacity or its certified regime. The coding and degradability steps use Devetak and Shor. See the [related-work account](../references/RELATED_WORK.md) for the primary sources.
