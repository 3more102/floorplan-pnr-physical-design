.PHONY: help check matrix cts-matrix macro-plan eco-plan qor dashboard run-report manifest gate synth-openroad pnr-openroad signoff-openroad debug-reports timing-triage cts-summary mmmc-check evidence-bundle orfs orfs-mc pnr-icc2 clean tree package

help:
	@echo "Targets:"
	@echo "  check           - static project/audit checks"
	@echo "  matrix          - create 45-case floorplan experiment matrix"
	@echo "  cts-matrix      - create 48-case CTS tuning experiment matrix"
	@echo "  macro-plan      - generate disabled-by-default manual macro placement Tcl"
	@echo "  eco-plan        - build timing ECO plan only from measured timing evidence"
	@echo "  qor             - rank completed matrix entries (real metrics only)"
	@echo "  dashboard       - build HTML QoR dashboard from real reports"
	@echo "  run-report      - build Markdown stage/QoR evidence report"
	@echo "  manifest        - record tool/environment reproducibility metadata"
	@echo "  gate            - non-strict QoR gate; skips missing metrics"
	@echo "  synth-openroad  - synthesize small demo RTL with Yosys + Sky130 liberty"
	@echo "  pnr-openroad    - direct OpenROAD floorplan -> placement -> CTS -> route"
	@echo "  signoff-openroad - optional antenna/filler/RCX/IR-EM extension"
	@echo "  debug-reports   - raw CTS/timing/structural reports + parsed summaries"
	@echo "  timing-triage   - summarize existing setup/hold path reports"
	@echo "  cts-summary     - summarize an existing OpenROAD report_cts output"
	@echo "  mmmc-check      - validate template scenario inputs; never claims signoff"
	@echo "  evidence-bundle - package only existing backend evidence + checksums"
	@echo "  orfs            - run advanced backend_soc_top through OpenROAD Flow Scripts"
	@echo "  orfs-mc         - run multi-clock backend_soc_mc_top through ORFS"
	@echo "  pnr-icc2        - run ICC2 import -> floorplan -> PG -> place -> CTS -> route"
	@echo "  package         - create a clean ZIP outside the repository directory"
	@echo "  clean           - remove generated logs/reports and PnR artifacts"
	@echo "  tree            - show project files"

check:
	python3 tools/check_project.py
	python3 tools/repo_audit.py

matrix:
	python3 experiments/floorplan_matrix.py

cts-matrix:
	python3 experiments/cts_matrix.py

macro-plan:
	python3 tools/generate_macro_placement.py

eco-plan:
	python3 tools/timing_eco_plan.py

qor:
	python3 tools/qor_compare.py

dashboard:
	python3 tools/build_dashboard.py

run-report:
	python3 tools/generate_run_report.py

manifest:
	python3 tools/create_run_manifest.py

gate:
	python3 tools/report_gate.py

synth-openroad:
	cd scripts/openroad && ./run_yosys.sh

pnr-openroad:
	cd scripts/openroad && ./run_all.sh

signoff-openroad:
	cd scripts/openroad && ./run_signoff_extensions.sh

debug-reports:
	cd scripts/openroad && ./run_debug_reports.sh

timing-triage:
	python3 tools/timing_triage.py

cts-summary:
	python3 tools/cts_summary.py

mmmc-check:
	python3 tools/validate_mmmc.py

evidence-bundle:
	python3 tools/build_evidence_bundle.py

orfs:
	./scripts/orfs/run.sh

orfs-mc:
	./scripts/orfs/run_mc.sh

pnr-icc2:
	cd scripts/icc2 && icc2_shell -f run_all.tcl | tee ../../logs/icc2_run.log

package:
	@rm -f ../FloorPlan_PnR_Project.zip
	@cd .. && zip -qr FloorPlan_PnR_Project.zip FloorPlan_PnR_Project \
		-x 'FloorPlan_PnR_Project/.git/*' \
		-x 'FloorPlan_PnR_Project/logs/*.log' \
		-x 'FloorPlan_PnR_Project/**/__pycache__/*' \
		-x 'FloorPlan_PnR_Project/**/*.pyc'
	@echo "Created ../FloorPlan_PnR_Project.zip"

clean:
	rm -rf logs/* reports/*
	find results -type f ! -name '.gitkeep' ! -name 'floorplan_matrix.csv' -delete
	rm -f netlist/pnr_demo_top_synth.v

tree:
	find . -maxdepth 4 -type f | sort
