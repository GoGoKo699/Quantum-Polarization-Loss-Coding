# Numerical verification

From the repository root, install the pinned NumPy and SymPy versions and run the four verification scripts with Python 3.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/verify.py
python3 verification/verify_three_carriers.py
python3 verification/verify_polarization_one_letter.py
python3 verification/certify_polarization_superadditivity.py
```

The script enumerates the spin-sector distribution of the uniform singlet for even blocks through 128 carriers. At $x=0.8$ and $y=0.4$, it gives $0.078$ qubits per emitted carrier for the four-carrier block and a long-coherence limit of about $0.22647$. It also checks that equal polarization survival gives the binomial loss law and that coherent information vanishes on $x+y=1$.

An independent calculation constructs the four-qubit singlet projector from swaps and applies the filter directly for every survival pattern. The script compares spin weights, entropies, and gauge-independent permutation moments across twelve seeded polarization orientations. The two-survivor checks verify that two orthogonal singlet inputs produce different public spin tags. They also compare the exact logical tag and mask-only effects against direct filtering on every logical matrix unit at several spectra, including unequal transmissivities below the capacity threshold and singular endpoints. The operator check applies the degrading filter to the four matrix units of the encoded qubit and compares its output with the direct complementary channel. The script also checks the coin-conditional antidegrading contractions at representative spectra at and below the threshold, including singular endpoints.

The three-carrier script constructs the two gauge embeddings in the physical computational basis and the pair-spin projections using swaps. It checks the trine overlaps, compares the predicted and direct logical mask and spin effects at 441 spectra including the endpoints, and checks the isotropic identity-versus-erasure weight on the equal-transmissivity grid. The [capacity proof](../science/three_carrier_capacity.md) supplies the all-code converse and the exact degrading and antidegrading maps.

The one-letter script uses the physically compressed singlet projectors. It compares direct full flagged output entropies at 3,600 random input orientations with the analytic optimum at the matching Bloch radii, tests isotropic limits and reproduces the strictly positive biased-input example where the maximally mixed input is nonpositive. It checks the concavity inequalities and near-onset expansion at representative parameters. The written theorem proves the continuous one-letter maximum and positivity criterion.

The superadditivity certificate uses exact rational/algebraic matrices for the stated two-letter input. It constructs unnormalized spectra from exact characteristic polynomials and isolates every eigenvalue with rational intervals; outward-rounded Decimal arithmetic encloses their entropy. It also bounds the one-letter maximum on the full interval using 4,096 monotonicity cells. The certificate verifies an upper bound below 0.000898464830 for twice the one-letter optimum and a lower bound above 0.001111525226 for the two-letter coherent information. Physical rates divide by six. This proves strict superadditivity at that spectrum, not equality with the regularized capacity or positivity below the one-letter threshold. See the [theorem and certificate](../science/three_carrier_coherent_information.md).
