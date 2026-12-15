# Supply Chain Optimization: Decision-Making Through Case Studies

Companion to *Supply Chain Optimization: Decision-Making Through Case Studies: 12 Applied Business Cases in Mathematical Modeling and Supply Chain Planning*, Biray Koçak.

## About the book

**Supply Chain Optimization: Decision-Making Through Case Studies**  
*12 Applied Business Cases in Mathematical Modeling and Supply Chain Planning*  
**Author:** Biray Koçak (2026)

This book presents twelve applied business cases connecting mathematical modeling, supply chain planning, and managerial decision-making. Designed for university students, instructors, and professionals in logistics, supply chain management, and operations management, it explores optimization problems through business scenarios, analytical models, Excel Solver, and Python examples.

### Supply chain optimization topics and learning resources

Readers can practice mathematical modeling for supply chain planning, objective functions, decision variables, constraints, linear programming and mixed-integer optimization. The optional reader companion includes Excel Solver exercises, Python optimization examples using SciPy, and synthetic case datasets for exploring quantitative business decisions.

### Available editions on Amazon

- [Paperback — Supply Chain Optimization: Decision-Making Through Case Studies](https://www.amazon.com/dp/B0HVZ1XV9R)
- [Hardcover — Supply Chain Optimization: Decision-Making Through Case Studies](https://www.amazon.com/dp/B0HW1QFVS8)
- [Kindle eBook — Supply Chain Optimization: Decision-Making Through Case Studies](https://www.amazon.com/dp/B0HW196C7T)

First Edition reader companion (v1.0.1, documentation-only update to v1.0.0). All data are synthetic teaching data, not records of actual firms. The core cases can be completed from the book without downloading these files. **This is a reader practice package, not a secure assessment package:** the workbook contains preloaded reference decisions, and the guide and scripts expose worked results. Do not distribute it as a blind student assessment.

## Excel laboratory

1. Extract the entire ZIP archive (or use GitHub Code → Download ZIP).
2. Keep `Excel_Labs.xlsx` unchanged as your reference copy; make a working copy for each exercise.
3. Open the workbook in desktop Microsoft Excel. Enable the Solver add-in and follow `Solver_Guide.md` to configure each model. Solver settings are not preinstalled. Use Simplex LP with the indicated integer restrictions and zero integer optimality tolerance where available.
4. D4 is the objective, D7 onward the decision cells, B/C the bounds, E the objective coefficients, F the integrality flags. The guide specifies each case's actual ranges and constraint rows. The workbook is the standardized matrix layout, not the alternative hand-built layout shown in the book.
5. G4 is a diagnostic summary, not a Solver constraint or proof of optimality. Inspect Solver's status, feasibility and objective. Reset to a fresh copy for each scenario.

The workbook is byte-identical to the technically accepted RC9 workbook. Historical native Solver evidence covers 24 scenarios (23 optimal, one expected infeasible); subsequent native Excel acceptance covers 1,380 recalculation checks and 36 G4 guard checks. These are limited to the tested scenarios. The package's Python checker does not run desktop Excel or Solver.

## Python examples

Tested with Python 3.13.5, NumPy 2.3.5 and SciPy 1.17.0. These third-party packages are separately installed under their own licenses; they are not bundled. A commercial solver is not required for the Python examples. Other environments may require compatible versions.

From the extracted directory:

```sh
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe verify_companion.py
.\.venv\Scripts\python.exe python/listing_01.py
# macOS/Linux (instead of the Windows commands):
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python verify_companion.py
.venv/bin/python python/listing_01.py
```

`python/listing_01.py` through `python/listing_12.py` are the standalone examples printed in the book. They embed their input parameters; editing a JSON/CSV file does not automatically change these scripts or Excel. To explore a scenario, edit a working copy of the relevant script or model inputs manually. The JSON and CSV datasets are optional machine-readable case and scale-extension inputs, including some supplied baselines. They do not include the private validation scripts, full solution key or review files. The larger scale datasets are not executed by the twelve base listings.

`verify_companion.py` checks the SHA-256 manifest and runs all twelve listings, checking their printed reference objectives and selected scenario outputs for Cases 9 and 11. It does not certify every model or all possible inputs. Numerical solution vectors may differ for alternative optima.

## Distribution

See `LICENSE.md` for educational-use terms. The paid book, its cover and manuscript are not included or licensed. The public repository is https://github.com/biraykocak/supply-chain-optimization-case-studies. The verified first-edition baseline remains available at https://github.com/biraykocak/supply-chain-optimization-case-studies/tree/v1.0.0. This documentation update does not change the workbook, Python examples, datasets or license.
