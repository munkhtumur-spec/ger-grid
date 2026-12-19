# GER GRID V12

**Munkhtumur Chinzorig** · Research dataset · Version 12.0.0

[Research website](https://munkhtumur-spec.github.io/ger-grid/) · [Release files](https://github.com/munkhtumur-spec/ger-grid/releases/tag/v12.0.0) · [Zenodo DOI 10.5281/zenodo.25419919](https://doi.org/10.5281/zenodo.25419919)

Chinzorig, M. (2026). *GER GRID V12: Constraint-aware computational ger-neighborhood design* (Version 12.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25419919

This computational study explores a synthetic one-hectare ger-neighborhood block in Ulaanbaatar with twelve household plots. It evaluates geometry, access and infrastructure constraints under specified research assumptions.

Of 985 unique configurations, 619 failed at least one required check and 366 remained unverified. The admissible Pareto table was empty. These results apply to the configurations and assumptions evaluated. Field calibration, site surveys and regulatory approval remain outstanding.

The CSV in results/ contains the configuration identifiers and classification counts extracted from the original optimization/designs.csv. Run `python verify_results.py` to check the results table using the Python standard library. A numerical replay requires the full research archive, its predecessor archives and dependencies.

## Research question and method

Can twelve plots share a block while meeting the required checks for access, geometry and infrastructure, including modeled disruptions? The campaign combined a structured grid of 648 configurations with additional search and comparison cases. It screened parcel boundaries, access to water kiosks, winter sun and utility conditions. Detailed solver evidence applied only to matching conditions. A single documented violation was enough to fail a design. Unresolved mandatory checks prevented admission even when no violation was demonstrated.

Of the 619 failures, 526 included a Phase A kiosk-to-pit separation below the assumed 25 m threshold. A configuration can fail multiple checks. This threshold is a scenario assumption. No robustly feasible configuration emerged. The search does not establish that every possible layout fails.

## Inspect and verify

Open [the study page](docs/index.html). The [design table](docs/designs.csv) has one row per ID. The failed column lists violated checks, failed_count counts violations and unverified_count counts unresolved checks. Distances use metres, areas use square metres and durations marked h use hours. The [Pareto table](docs/pareto.csv) intentionally contains only headers.

Run `python verify_results.py` from the repository root with Python 3.10 or later. No packages are needed. It checks both original CSV hashes, all four extract fields by ID, the failure counts and the empty front. The [release notes](RELEASE.md) describe the scope.

For a numerical rerun, obtain the separate GER_GRID_V12_Final_Research.zip with SHA-256 547bcee3d898f98051d0c101e47c3e6807b24e7c039db282c36705c52abb184a. It is excluded pending rights and privacy review. On Windows x64, extract a working copy, create a Python 3.12 virtual environment, install reproduction/requirements.txt and follow the archive README for Node and solver setup. Run these commands in the extracted GER_GRID_V12 directory.

~~~sh
python reproduce.py history
python reproduce.py optimization
~~~

Compare optimization/designs.csv with docs/designs.csv by ID. This reproduces the optimization stage only. The archive's reproduction/clean_replay.py describes the wider workflow. The optimization stage alone omits later stress evidence in individual candidate certificates. No field measurements or new CFD runs are claimed.

## Credit and reuse

Munkhtumur Chinzorig defined the household design problem, research roadmap, comparison cases and criteria for accepting results. The research used EPANET, SWMM and Blender. This dataset does not include the paper, original project history or simulation engine. No field validation, institutional endorsement or peer review is claimed.

The original dataset and documentation are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The two verification scripts use the [MIT License](LICENSE-CODE.txt). Third-party material is excluded from these grants. See [CITATION.cff](CITATION.cff) for citation details.
