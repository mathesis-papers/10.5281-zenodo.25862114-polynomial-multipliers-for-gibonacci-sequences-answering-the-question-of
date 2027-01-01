Polynomial multipliers for gibonacci sequences
Haobo Ma and Wenlin Zhang. CC BY 4.0.

Run tectonic note.tex with Tectonic 0.17.0 or run pdflatex note.tex
twice. The bibliography is included. The linked Lean declaration
multipliers_iff proves the existence equivalence in Corollary 2.
The classification, uniqueness and extensions have written proofs.

Run each of these commands in this directory with Python 3.10 or later.
The scripts use integer recurrences and exact rational arithmetic.

python3 check.py
For 2 <= |t| <= 8, 1 <= k <= 24 and 0 <= n <= 96 this interpolates
the two parity polynomials for Corollary 2 and compares coefficients.

python3 seed.py
For (r,s) = (2,-4), (-3,-9), (2,-2), (-3,-3), |a| <= 2, |b| <= 6,
(a,b) nonzero, 1 <= k <= 12 and 0 <= n <= 48 this compares the fits
with Theorem 1(4). Columns give r, s, then counts of exclusions, zero
targets and nonzero fits.

python3 other.py
For the 13 pairs in the script, |a| <= 2, |b| <= 3, nonzero seed
pairs and 2 <= k <= 8, this compares the predictions with the
interpolated coefficients through n = 36 or checks the complete
period of six. Constant or alternating geometric inputs are omitted.
The finite checks illustrate the identities and exclusions.
