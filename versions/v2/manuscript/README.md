# Fixed-ratio stability after Principia’s counterexample to Karp’s Conjecture 2

Build the note with Tectonic 0.17.0:

```sh
tectonic note.tex
```

Alternatively, run `pdflatex note.tex` twice. The bibliography is included in `note.tex`.

Run `python3 verify.py` with the Python standard library to check equation (4).
The checker confirms the degree and coefficient signs, compares two exact
evaluations of the value and derivative, and checks the negative real-part
sign at `20+750i`. It checks one parameter choice: `n=20`, both shifts `1000`.
`checker-output.txt` gives the expected output.

Theorem 1 is a written proof of the fixed-ratio family root count, including the limiting boundary. The declaration
[`result`](https://github.com/the-omega-institute/trureturing/blob/e277c80d045570daf43bd03b4e313f7ce457b4e2/D5/S3/Analytic/SeriesInequalities/KarpRisingFactorialHurwitzRefutation.lean)
in the pinned Lean file proves the negation of Karp’s universal assertion
using `n=20` and sufficiently large equal shifts.

License: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
