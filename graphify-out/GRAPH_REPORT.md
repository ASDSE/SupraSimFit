# Graph Report - SupraSimFit  (2026-12-08)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 9597 nodes · 26319 edges · 269 communities (169 shown, 100 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 2532 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3a69bccf`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Error Model Sources
- Assay Module Definitions
- Reference Screen Rendering
- Fit Diagnostics Statistics
- Theme and Figure Painting
- Linearised Projected Fits
- Input-Aware Fitting
- IDA Assay Fitting Pipeline
- Export Multiple Dialog
- Input Uncertainty Specs
- Results CSV Export
- Sensitivity Result Formatting
- Button and Checkbox Widgets
- Hidden Fits Tests
- Menu and Popover Painting
- Variance Budget Computation
- Fit Result Container
- Joint Confidence Region
- Ka Profile Intervals
- Painted Text and Axes
- Noise Law Model
- Simulation Settings
- Profile Likelihood Fitting
- Measurement Set Container
- Card and Label Widgets
- Budget and Analysis Form
- Validation Table Tests
- Data Preprocessing Pipeline
- Plot Appearance Settings
- Parameter Summary Formatting
- DBA Assay Model
- Dye-Alone Calibration Assay
- Error Model Entry Form
- Base Assay Class
- User-Facing Labels
- Validation Coverage Checks
- Fit Diagnostics Serialization
- Ensemble Statistics and Metrics
- Validation Store Tests
- Path Problem Geometry
- Confidence Verdict Rejections
- Dark Mode Appearance
- Dataset Loading
- Shared and Addition Errors
- 1:2 Host-Guest Assay
- Validation Data Generation
- Main Window Sessions
- Ka Grid Intervals
- Measurement Set Tests
- Session Fit and Export Actions
- Session Editing and Status
- Confidence View
- GUI Layout Tests
- Binding Conditions Entry
- Binding Help and Tests
- Validation Scenario Grids
- Session Display State
- Reference Interval Validation
- Validation Run Jobs
- Conflict Verdict Sentences
- Sobol Sensitivity Indices
- Interval Inflation Factor
- Binding Form Model
- Session Model State
- Interval Chart Widget
- Binding View
- Sensitivity View Blocks
- Validation Scenario IDs
- Validation Statistics Ladder
- EnSight File Reader
- Binding View Tests
- BMG Workbook Parser
- Fit and Import Actions
- Jasco File Reader
- Titration Simulation
- Input Uncertainty Controls
- Saved Figure Tests
- Reader Registry Protocol
- Measurements View
- Plot Appearance Tests
- Dilution Recovery Fitting
- Variable Projection Profiles
- Graph CI Workflow
- Session Lifecycle Tests
- Results Serialization Tests
- Build and Release Workflow
- Confidence View Tests
- Uncertainty View Tests
- Session Export Actions
- Addition Error Validation
- Replica Signal Access
- Z-Score Replica Filter
- Fit View Reproduction
- CSV File Reader
- Plot Zoom Navigation
- Per-Replicate Fit Tests
- Imported Result Verification
- Concentration Vector IO
- Tab-Separated Reader Writer
- Fit Results View
- Main Window Views
- Results File Provenance Checks
- Session Model Consistency Tests
- Parameter Summary Reporting
- Background Sensitivity Runner
- Help Window Text
- Measurement Identity Keys
- Concentration Data Validation
- Multi-File Replicate Loading
- Fit Result Serialization
- Empty States and Demo
- Slider Knob Scaling
- GUI Layout Rule Checks
- GUI Render Test Helpers
- Value and Interval Formatting
- Simulation View
- Simulation Plots and Overlay
- Sensitivity Worker Processes
- Update Check Lifecycle Tests
- Fit Cancellation Test Stubs
- Sensitivity Export Fixtures
- Session Model Rule Tests
- Uncertainty Budget Validation
- Replicate Outlier Detection
- Update Check and Download
- Download Worker Dialog
- Session Copy and Cancellation
- Unit Display Formatting
- Analysis Configuration and Simulation
- Validation Check Rows
- Reference F-Test Profiles
- Dropdown Widget
- Session Data and Replicates
- Titration Data and Plot Axes
- Dilution Conditions
- Session Data Edits and Clearing
- Session Closing Tests
- Units and Fit Pipeline Design
- Fit Worker Cleanup Tests
- Plain Text Labels
- Shared Error Sources
- Budget Validation Cases
- Conditional Fit Results Tests
- Datasets and Design System
- Parameter Kinds and Binding Constants
- Results Export and Import
- Files Table Widget
- Species Readout Widget
- Input-Aware Documentation Tests
- Input-Aware Validation Grid
- Slider Widget
- Titration Plot Widget
- Lack-of-Fit Parameter Tests
- Per-Replicate Fit Recovery
- Uncertainty Spread Bars
- Word-Breaking Label
- Fit Config Serialization
- Result Mismatch Notes
- Conditions Form Layout
- Render Harness Tests
- Fit Refusal Messages
- Stepwise Mass Balance Tests
- Simulated Truth Conditions
- Plot Zoom and Pan
- Sensitivity Panel Tests
- Test Store Fixtures
- Replicate Statistics Round Trip
- Interval Widening Reasons
- Parameter Bound Entry
- Sidebar and Status Bar
- Bound Estimate Formatting
- Error Warning Handling
- Side Panel Label Width
- Session Settings
- Plot Export Components
- Stepwise Assay Registration
- DBA Forward Model Tests
- Replica Display Labels
- Project Docs and References
- Run Input Locking Tests
- Replicate Fit Quality Scores
- Data Load Integrity Tests
- Root Solver Robustness
- Forward Model Equilibrium Checks
- Data Fingerprint and Refusals
- Profile Interval Literature
- Status Dot Widget
- Session Test Fixtures
- On-Bound Estimate Display
- R² Formatting
- Competitive Binding Model Tests
- Replicate Noise Variance
- Titration Legend Redraw
- Replicate Spread Columns
- Stepwise Reference Solve
- Stepwise Release Precision
- Solver Speciation Robustness Tests
- Validation Code Hashing
- Validation Seed Ladder
- Binding Constant Profiles
- Sobol Sensitivity Analysis
- Simulated Data Export
- GUI Command Actions
- Error Source Statements
- Simulation Measurement Set
- Parameter Name Formatting
- Assay Category Metadata
- Input Error Quantiles
- Misfit and Conflict Tests
- Tooling Configuration
- Second Constant Pretest
- Plot Labels and Export
- Diagnostic P-Values
- Slider Value Setting
- Session Views Package
- Titrant Perturbation Check
- Replicate Exclusion Check
- Combined Test Findings
- Combined Misfit Verdict
- Profile Reading Drawing
- Profile Curve Height
- Profile Cut-off Threshold
- Light/Dark Mode Switching
- Titration Plot Contents
- Titration Fit Plot
- Binding Constant Spread
- Error Budget Spread
- Ka Sample Histogram
- Binned Ka Samples
- Widgets Package
- The true value of every binding constant the fit is free to move.
- The dataset of one (scenario, seed): the truth, the measurement and the inputs…
- before-after check

## God Nodes (most connected - your core abstractions)
1. `AssayType` - 286 edges
2. `ErrorModel` - 242 edges
3. `MeasurementSet` - 232 edges
4. `InputSpec` - 222 edges
5. `FitConfig` - 217 edges
6. `FitResult` - 202 edges
7. `SessionModel` - 200 edges
8. `Theme` - 193 edges
9. `Projection` - 192 edges
10. `IDAAssay` - 160 edges

## Surprising Connections (you probably didn't know these)
- `test_the_settings_show_what_the_mode_needs_and_lock_during_a_run()` --uses--> `SensitivityMode`  [INFERRED]
  tests/unit/gui/test_sensitivity_view.py → core/pipeline/sensitivity.py
- `curve()` --calls--> `Curve`  [INFERRED]
  tests/unit/gui/test_results.py → gui/confidence.py
- `scores_off_by()` --indirect_call--> `released()`  [INFERRED]
  tests/unit/test_released_results.py → gui/main_window.py
- `Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save)` --conceptually_related_to--> `Variable projection fit`  [AMBIGUOUS]
  docs/fitting_workflow.jpg → docs/scientific-summary.md
- `_ka_keys()` --uses--> `ParamKind`  [INFERRED]
  gui/confidence.py → core/assays/registry.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Evidence-stage measurement runs and their scripts** — docs_testing_evidence_r5_timing_run, docs_testing_evidence_r2_coverage_run, docs_testing_evidence_r3_sysmon_crosscheck, docs_testing_evidence_attribution_plugin, docs_testing_evidence_scripts_durations, docs_testing_evidence_scripts_coverage_tables [EXTRACTED 0.85]
- **Ka confidence interval construction** — docs_scientific_summary_f_test_interval, docs_scientific_summary_design_effect, docs_scientific_summary_input_aware_interval, docs_scientific_summary_one_step_pretest, docs_scientific_summary_noise_law [EXTRACTED 0.85]
- **How a validation rate is judged** — validation_readme_bradley_criterion, validation_readme_clopper_pearson, validation_readme_ladder, validation_readme_operating_characteristic, validation_readme_ladder_operating_characteristic [EXTRACTED 0.85]
- **Rates no validation check claims, deferred to issues** — docs_testing_properties_sm_6, docs_testing_properties_nl_5, docs_testing_properties_issue65, docs_testing_properties_issue66 [EXTRACTED 0.90]
- **Saved figure export pipeline** — docs_design_design_saved_figure, docs_design_design_export_stacked, docs_design_design_export_widget, docs_design_design_figure_head [EXTRACTED 0.90]
- **Model tests superseded by exact-arithmetic precision tests** — tests_unit_test_models, tests_unit_test_stepwise_binding, tests_unit_test_equilibrium_precision [EXTRACTED 0.90]
- **Model checking verdict combining misfit and conflict tests** — docs_scientific_summary_verdict, docs_scientific_summary_lack_of_fit, docs_scientific_summary_conflict_statistic, docs_scientific_summary_input_aware_interval [EXTRACTED 0.90]
- **Property sections supporting the paper's eight claims** — docs_testing_properties_claim_mapping, docs_testing_properties_section_d_fit, docs_testing_properties_section_e_noise_law, docs_testing_properties_section_f_intervals, docs_testing_properties_section_g_input_aware, docs_testing_properties_section_h_additions, docs_testing_properties_section_j_sensitivity, docs_testing_properties_section_k_simulation [EXTRACTED 0.90]
- **The five verdicts of the core test map** — docs_testing_plan_verdict_keep, docs_testing_plan_verdict_rewrite, docs_testing_plan_verdict_merge, docs_testing_plan_verdict_remove, docs_testing_plan_verdict_defer [EXTRACTED 1.00]
- **Staged test-suite pass** — docs_testing_status_stage_1_core_property_catalogue, docs_testing_status_stage_2_evidence_run, docs_testing_status_stage_3a_core_test_map, docs_testing_status_stage_4_per_module_migration [EXTRACTED 1.00]
- **Governance rules of the test-suite pass** — docs_testing_brief_what_stays_unchanged, docs_testing_brief_scientific_tolerances, docs_testing_brief_defect_policy [INFERRED 0.75]
- **Example assay datasets** — data_dba_system_host_to_dye, data_gda_system, data_ida_system, data_dye_alone [INFERRED 0.80]
- **Checks fit through the interface's own calls** — validation_readme_fit_measurement_set, validation_readme_fit_measurement_set_per_replica, validation_readme_fit_profile [INFERRED 0.80]

## Communities (269 total, 100 thin omitted)

### Community 0 - "Error Model Sources"
Cohesion: 0.01
Nodes (122): ParamKind, offsets_held_at_zero(), projectable(), Amount, binding_constants(), _bound_text(), ConditionEntry, _dye_alone_help() (+114 more)

### Community 1 - "Assay Module Definitions"
Cohesion: 0.02
Nodes (112): Screen, appearance(), theme(), _add_grid_line(), apply_plot_theme(), axis_box(), fit_line(), _follow_ticks_with_grid() (+104 more)

### Community 2 - "Reference Screen Rendering"
Cohesion: 0.02
Nodes (106): HG2Assay, IDAAssay, MeasurementSet, fit_assay(), fit_measurement_set(), FitConfig, _resolve_bounds(), fit_profile() (+98 more)

### Community 3 - "Fit Diagnostics Statistics"
Cohesion: 0.03
Nodes (101): ErrorModel, default_worker_count(), estimated_fit_count(), estimated_model_solves(), run_sensitivity(), SensitivityConfig, SensitivityMode, test_fitted_constants_follow_the_concentration_unit() (+93 more)

### Community 4 - "Theme and Figure Painting"
Cohesion: 0.02
Nodes (34): Button, diamond(), Field, FileCard, _focus_ring(), IntervalChart, LegendRow, _menu_command() (+26 more)

### Community 5 - "Linearised Projected Fits"
Cohesion: 0.03
Nodes (93): _addition_loading(), _aware_params(), _common_fields(), _diagnose(), _finite_or_none(), _fit_weighted(), _misfit(), _point_weights() (+85 more)

### Community 6 - "Input-Aware Fitting"
Cohesion: 0.03
Nodes (40): BaseAssay, AssayMetadata, get_metadata(), list_assay_types(), fit_view(), _at_bound(), fit_replica_ids(), _legacy_input_ids() (+32 more)

### Community 7 - "IDA Assay Fitting Pipeline"
Cohesion: 0.02
Nodes (68): test_what_is_drawn_keys_the_measurement_and_what_is_stated_keys_the_case(), test_what_the_fit_is_told_leaves_the_measurement_alone(), id_digest(), test_a_field_that_changes_the_data_changes_the_id(), test_a_noise_floor_says_nothing_without_noise_that_grows_with_the_signal(), test_a_replicate_that_departs_from_the_rest_reaches_the_key_its_measurements_hang_on(), test_a_scenario_refuses_a_shared_source_it_cannot_carry(), test_a_scenario_refuses_a_stock_that_says_nothing() (+60 more)

### Community 8 - "Export Multiple Dialog"
Cohesion: 0.02
Nodes (45): AxisScale, badge(), Callout, canvas_section(), card_edge(), card_fill(), _card_rule(), copyable() (+37 more)

### Community 9 - "Input Uncertainty Specs"
Cohesion: 0.03
Nodes (59): _all_valid(), _competitive_free_host(), competitive_signal_point(), _competitive_speciation(), _competitive_species_grid(), competitive_species_point(), dba_signal(), dba_species() (+51 more)

### Community 10 - "Results CSV Export"
Cohesion: 0.03
Nodes (79): _density_ratio(), is_shared(), source_name(), spec_bounds(), _to_fraction(), SensitivityResult, _assay(), _axis_value() (+71 more)

### Community 11 - "Sensitivity Result Formatting"
Cohesion: 0.04
Nodes (82): export_results_csv(), diagnostic_cells(), ends(), number(), _csv_rows(), _diluted_shared_result(), _input_aware_result(), _law() (+74 more)

### Community 12 - "Button and Checkbox Widgets"
Cohesion: 0.02
Nodes (82): test_replicates_the_fit_left_out_are_named_with_what_the_intervals_rest_on(), _laid_out_width(), _on_bound(), _over_white(), _replicates_on_bound(), _show(), _shown_fits(), _shown_text() (+74 more)

### Community 13 - "Hidden Fits Tests"
Cohesion: 0.03
Nodes (26): ConditionalFit, FitResult, _binding_constant_keys(), _ka_boxes(), parameters_on_bound(), _replicate_values(), summarize_parameters(), _verdict_note() (+18 more)

### Community 14 - "Menu and Popover Painting"
Cohesion: 0.03
Nodes (42): calculate_fit_metrics(), linear_regression(), _fitted_offsets(), verify_imported_result(), _refusal_reason(), TestFingerprint, TestCalculateFitMetrics, TestLinearRegression (+34 more)

### Community 15 - "Variance Budget Computation"
Cohesion: 0.03
Nodes (46): noise_law(), NoiseBasis, NoiseLaw, _share_set(), _two_digits(), _fit_perturbed(), main(), _evaluate() (+38 more)

### Community 16 - "Fit Result Container"
Cohesion: 0.03
Nodes (39): Appearance, Figure, ReplicateChip, ShiftBar, Toggle, tool_button(), stylesheet(), Theme (+31 more)

### Community 17 - "Joint Confidence Region"
Cohesion: 0.03
Nodes (49): JointRegion, _decades_apart(), _reference(), test_a_coefficient_the_minimum_holds_on_its_bound_is_not_counted_in_either_computation(), test_a_constant_whose_objective_falls_to_its_bound_rests_on_it_in_both_computations(), test_a_second_step_the_data_show_keeps_its_lower_limit(), test_data_with_one_binding_step_give_the_second_constant_no_lower_limit(), test_the_reference_edge_is_where_an_exhaustive_computation_puts_it() (+41 more)

### Community 18 - "Ka Profile Intervals"
Cohesion: 0.03
Nodes (44): elasticities(), elasticity_perturbations(), homogeneity_sum(), identity_applies(), input_name(), perturbable_inputs(), _check_design_size(), _evaluate_batch() (+36 more)

### Community 19 - "Painted Text and Axes"
Cohesion: 0.03
Nodes (67): AwareProfile, ProfileResult, ProfileSet, KaInterval, _bump_profile(), _conflicted(), _crossings(), _pixel() (+59 more)

### Community 20 - "Noise Law Model"
Cohesion: 0.03
Nodes (41): _config_to_dict(), AdditionError, constraints(), shared_key(), SharedSource, source_problems(), specs_from_dict(), specs_to_dict() (+33 more)

### Community 21 - "Simulation Settings"
Cohesion: 0.03
Nodes (49): _block_order(), _count_on_bound(), sobol_design(), sobol_indices_from_outputs(), sobol_indices_with_ci(), estimate_of(), quantities(), SobolEstimate (+41 more)

### Community 22 - "Profile Likelihood Fitting"
Cohesion: 0.04
Nodes (21): apply_preprocessing(), PreprocessingStep, register_step(), _header_comment(), _iter_points(), write_measurements_csv(), write_measurements_txt(), load_measurements() (+13 more)

### Community 23 - "Measurement Set Container"
Cohesion: 0.04
Nodes (54): linear_signal(), addition_loading(), _require_rising(), _draw(), _with_points(), _rest_coefficients(), _as_count(), _build_assay() (+46 more)

### Community 24 - "Card and Label Widgets"
Cohesion: 0.03
Nodes (8): CompactIntervals, ConcentrationGrid, NavItem, ProgressLine, ReadoutCard, SectionHeader, Segmented, SessionSwitcher

### Community 25 - "Budget and Analysis Form"
Cohesion: 0.04
Nodes (14): BarChip, _clear(), HeatmapFigure, IndexChartView, IndexLegend, _sample_fill(), SampleHistogram, x_of() (+6 more)

### Community 26 - "Validation Table Tests"
Cohesion: 0.04
Nodes (46): facts(), test_a_closed_interval_that_misses_the_truth_is_counted_over_every_fit(), test_a_closed_lower_edge_of_the_second_constant_above_the_truth_is_counted_whatever_the_upper_side_does(), test_a_verdict_that_blames_the_model_the_inputs_or_both_is_a_false_alarm_on_good_data(), test_the_coverage_of_a_weighted_fit_is_split_by_how_far_its_weights_spread(), test_the_one_step_null_judges_a_second_constant_closed_below(), test_the_replicate_metrics_count_a_fit_that_lost_a_clean_replicate_once(), test_the_reported_coverage_is_read_by_the_largest_entry_error_and_never_judged() (+38 more)

### Community 27 - "Data Preprocessing Pipeline"
Cohesion: 0.04
Nodes (62): _cochran_limit(), FT-1 Noise-free recovery (10⁻⁴ decade), top(), _compensated_bounds(), _hand_built(), _ida(), _independent_first_constant_minimum(), _independent_one_ka() (+54 more)

### Community 28 - "Plot Appearance Settings"
Cohesion: 0.03
Nodes (30): _again_on_display(), main(), _pointer(), render_all(), render_screen(), Test-suite evidence, Four tests failing on base f4658958, core.pipeline.sensitivity._fit_perturbed (+22 more)

### Community 29 - "Parameter Summary Formatting"
Cohesion: 0.03
Nodes (37): WhatIf, AnalysisForm, _heatmap(), _plain(), test_a_fixed_seed_must_be_a_whole_number_the_analysis_accepts(), test_a_heatmap_axis_reaching_zero_at_its_span_blocks_the_run_naming_it_and_the_span(), test_a_heatmap_axis_that_is_fixed_used_twice_or_shared_only_blocks_the_run_naming_the_input(), test_a_new_run_going_is_said_only_where_run_state_shows() (+29 more)

### Community 30 - "DBA Assay Model"
Cohesion: 0.05
Nodes (45): InputSpec, SpecKind, restate(), TestStatedUncertainty, test_a_heatmap_axis_stated_in_its_own_unit_against_a_zero_value_is_left_to_input_uncertainty(), test_a_waiting_conversion_is_made_against_the_condition_once_its_edit_is_finished(), _assert_spec(), _conditions() (+37 more)

### Community 31 - "Dye-Alone Calibration Assay"
Cohesion: 0.05
Nodes (40): Conflict, FitDiagnostics, InputShift, MisfitTest, Verdict, test_a_conflict_lists_as_its_correction_only_the_inputs_it_judged(), test_moved_inputs_the_test_did_not_reject_quote_the_test_not_a_bound(), test_moved_inputs_whose_test_could_not_run_say_they_were_not_tested_and_why() (+32 more)

### Community 32 - "Error Model Entry Form"
Cohesion: 0.05
Nodes (43): fake_run(), state_dilution(), _load(), _session(), _settle(), _start(), _state_an_uncertainty(), test_a_condition_that_is_not_a_number_refuses_the_fit_under_binding_model() (+35 more)

### Community 33 - "Base Assay Class"
Cohesion: 0.05
Nodes (12): Simulation, SimulationForm, SimulationProblem, test_a_single_replicate_or_a_lawless_overlay_is_refused_in_plain_words(), test_a_stated_stock_dilutes_the_totals_the_stock_lacks_through_the_fitters_forward_model(), test_choosing_dilution_offers_a_stock_ten_times_the_highest_titrant_concentration_of_the_grid(), test_every_model_opens_on_a_curve_with_every_species_coloured(), test_fit_in_new_session_carries_the_data_as_shown_and_only_the_conditions() (+4 more)

### Community 34 - "User-Facing Labels"
Cohesion: 0.05
Nodes (20): density(), _on_one_path(), _one_step_p(), _Point, _Problem, held(), held(), stacked() (+12 more)

### Community 35 - "Validation Coverage Checks"
Cohesion: 0.05
Nodes (34): rows(), test_a_check_reads_only_the_cases_it_names(), test_a_family_is_pooled_over_the_seeds_every_one_of_its_cases_reached(), test_a_family_one_of_whose_cases_has_no_rows_is_not_published_as_the_family_s_rate(), test_a_filter_prints_the_matching_cases_and_says_that_it_did(), test_a_filter_that_matches_nothing_reads_no_rows_at_all(), test_a_filtered_check_that_reads_its_parent_whole_says_so_rather_than_naming_no_cases(), test_a_gap_in_a_case_s_seeds_ends_the_prefix_the_family_is_pooled_over() (+26 more)

### Community 36 - "Fit Diagnostics Serialization"
Cohesion: 0.05
Nodes (33): test_a_change_in_how_a_row_is_generated_or_scored_retires_the_rows(), test_a_field_named_as_ignored_does_not_decide_the_exit_status(), test_a_field_one_run_writes_and_the_other_does_not_is_a_difference(), test_a_field_that_moved_is_named_with_its_case_and_seed(), test_a_half_written_line_costs_its_own_row_and_no_other(), test_a_key_only_one_run_holds_is_not_compared(), test_a_quantity_neither_run_could_produce_is_not_a_difference(), test_a_resumed_run_computes_only_the_missing_rows() (+25 more)

### Community 37 - "Ensemble Statistics and Metrics"
Cohesion: 0.05
Nodes (35): input_replica_ids(), ParameterSummary, replica_order(), _inputs_tested(), _consistent_text(), fmt_against(), fmt_concentration(), fmt_p() (+27 more)

### Community 38 - "Validation Store Tests"
Cohesion: 0.07
Nodes (47): AssayType, Projection, test_the_model_line_names_a_calibration_as_the_badge_does_and_claims_no_interval(), _residual_agrees(), _hg2(), test_each_of_two_binding_constants_gets_the_factor_of_its_own_column(), hg2_case(), test_a_node_solved_into_the_shallower_of_two_input_basins_does_not_cut_the_interval_short() (+39 more)

### Community 39 - "Path Problem Geometry"
Cohesion: 0.04
Nodes (34): aware(), dba_complex(), dba_signal_at(), fingerprint(), test_a_diluted_titration_is_measured_on_the_totals_each_point_carries(), test_a_diluted_titration_is_the_curve_the_assay_itself_draws(), test_a_noise_floor_joins_the_proportional_part_in_quadrature(), test_a_noisy_replicate_carries_three_times_the_noise_of_the_others() (+26 more)

### Community 40 - "Confidence Verdict Rejections"
Cohesion: 0.05
Nodes (14): _ka_grid(), _ka_text(), _norms(), residual(), q(), refined(), _refine_at(), _refine_minima() (+6 more)

### Community 41 - "Dark Mode Appearance"
Cohesion: 0.04
Nodes (9): _open_window(), _action(), FittingMainWindow, released(), _StatusBar, UpdateCheckWorker, test_load_data_offers_the_demo_and_fills_the_empty_session_on_screen(), test_a_new_session_says_nothing_of_a_stored_choice_the_launch_already_reset() (+1 more)

### Community 42 - "Dataset Loading"
Cohesion: 0.03
Nodes (26): FittingSession, side(), _SidePanel, _View, make_session(), build(), qapp(), analysed_session() (+18 more)

### Community 43 - "Shared and Addition Errors"
Cohesion: 0.05
Nodes (40): create_dba_dye_to_host(), create_dba_host_to_dye(), DBAAssay, TestDBAQuantityConditions, _dba(), _diluted(), _dye_alone(), _hg2() (+32 more)

### Community 44 - "1:2 Host-Guest Assay"
Cohesion: 0.04
Nodes (20): H2GAssay, The slow tests (31 functions, 1 123 s), Verdict: rewrite, dba_clean(), dba_noisy(), dye_alone_clean(), gda_clean(), gda_noisy() (+12 more)

### Community 45 - "Validation Data Generation"
Cohesion: 0.05
Nodes (32): rejections(), reports_conditional(), _axis(), badge(), callouts(), _count(), curve(), Curve (+24 more)

### Community 46 - "Main Window Sessions"
Cohesion: 0.06
Nodes (4): _edit(), edit(), _format_remaining(), retire()

### Community 47 - "Ka Grid Intervals"
Cohesion: 0.07
Nodes (13): fmt_misfit(), verdict_headline(), verdict_sentence(), _diagnostics(), _f_test(), _runs(), _shift(), test_every_fitted_value_reads_to_three_significant_figures_with_its_zeros() (+5 more)

### Community 48 - "Measurement Set Tests"
Cohesion: 0.07
Nodes (31): _replicate_additions(), addition_signal_loading(), _basis(), _factors(), inflation(), joint_inflation(), paule_mandel(), excess() (+23 more)

### Community 49 - "Session Fit and Export Actions"
Cohesion: 0.07
Nodes (35): status_messages(), _curves(), _data(), _deliver(), _diluted_session(), _import(), _shown(), test_a_dilution_difference_without_data_reads_as_a_sentence() (+27 more)

### Community 50 - "Session Editing and Status"
Cohesion: 0.06
Nodes (20): _linearised(), _edges(), _fixed_inputs(), cut(), reported(), result(), FittedParameters, ProjectedFit (+12 more)

### Community 52 - "GUI Layout Tests"
Cohesion: 0.06
Nodes (34): assay_class(), _concentration_keys(), _form(), test_a_binding_constant_is_entered_in_inverse_molar(), test_a_bound_set_from_code_is_the_very_number_it_was_written_from(), test_a_condition_that_cannot_be_used_is_named_and_reaches_no_fit_as_a_number(), test_a_dye_alone_bound_is_used_as_shown_so_retyping_it_changes_nothing(), test_a_lower_bound_above_the_upper_one_is_refused() (+26 more)

### Community 53 - "Binding Conditions Entry"
Cohesion: 0.05
Nodes (23): homogeneity_tolerance(), what_if(), axis_reaches_zero(), _withheld(), test_a_fixed_input_shows_no_amount_a_range_two_and_the_titrant_percent_only(), test_the_canvas_is_as_wide_whichever_kind_each_input_shows(), _additive_result(), gaussian_result() (+15 more)

### Community 54 - "Binding Help and Tests"
Cohesion: 0.06
Nodes (27): _overlay_data(), qapp(), test_every_painted_component_of_the_fitted_demo_gets_its_room_and_no_plot_header_is_cut(), _wait(), qapp(), test_every_menu_of_the_fitted_demo_fits_its_rows_and_its_window_and_marks_its_choice(), _wait(), settle() (+19 more)

### Community 56 - "Session Display State"
Cohesion: 0.06
Nodes (8): SessionModel, test_before_an_analysis_sensitivity_names_only_the_steps_still_to_take(), test_no_signal_reaches_an_edit_that_takes_no_argument_directly(), make_model(), build(), make_model(), build(), view()

### Community 57 - "Reference Interval Validation"
Cohesion: 0.06
Nodes (21): coverage_rows(), jobs(), test_a_case_stops_only_once_every_check_reading_it_has_passed_as_well(), test_a_case_that_fails_at_the_first_stage_goes_on_to_the_next(), test_a_case_whose_rate_has_passed_stops_where_it_is(), test_a_job_that_dies_is_stored_as_an_error_under_its_own_key(), test_a_one_step_null_case_can_fail_alone_and_pass_only_in_its_pooled_row(), test_a_pool_that_never_finishes_a_row_ends_the_run_rather_than_looping() (+13 more)

### Community 58 - "Validation Run Jobs"
Cohesion: 0.08
Nodes (14): _excluded_reason(), fit_measurement_set_per_replica(), ReplicateTest, assert_within_tolerance(), clean_pr_result(), _config(), _ida_conditions(), _ida_ms() (+6 more)

### Community 59 - "Conflict Verdict Sentences"
Cohesion: 0.06
Nodes (20): _note(), plot_appearance_note(), _row(), SettingsWindow, worker_label(), check_for_updates(), get_bool(), get_int() (+12 more)

### Community 60 - "Sobol Sensitivity Indices"
Cohesion: 0.09
Nodes (26): TitrationData, TitrationPlot, _axes(), _many(), test_grey_draws_every_replicate_in_one_colour(), test_twelve_replicates_take_twelve_colours_and_the_next_ones_the_next_shape(), _data(), plot() (+18 more)

### Community 61 - "Interval Inflation Factor"
Cohesion: 0.07
Nodes (14): Dropdown, axis_text_problems(), check(), clashing_names(), cut_axis_text(), cut_headers(), cut_labels(), cut_sideways() (+6 more)

### Community 62 - "Binding Form Model"
Cohesion: 0.07
Nodes (31): _drawn_labels(), _figure_texts(), _hold(), _near(), _shown(), test_a_failed_run_says_why_and_keeps_the_last_result_shown(), test_a_heatmap_reads_the_cell_under_the_pointer_and_the_entered_one_without(), test_a_run_counts_its_fits_on_the_status_bar_and_estimates_the_time_left() (+23 more)

### Community 63 - "Session Model State"
Cohesion: 0.07
Nodes (6): EnsightReader, _minimal_ensight(), _read_legacy_var_signal(), TestDispatch, TestParsing, TestSniffing

### Community 64 - "Interval Chart Widget"
Cohesion: 0.06
Nodes (27): _assert_back(), _assert_hidden(), _numbers(), _shown_session(), test_a_concentration_edited_and_typed_back_restores_the_fit(), test_a_condition_edit_hides_the_fit_once_finished_and_the_same_value_restores_it(), test_a_condition_that_cannot_be_read_hides_the_fit_and_says_so(), test_a_conditions_difference_with_no_name_is_said_even_beside_a_replicate_change() (+19 more)

### Community 65 - "Binding View"
Cohesion: 0.08
Nodes (29): second(), _bounded_solve(), _rank(), test_the_reference_counts_in_n_minus_p_only_what_its_best_fit_fitted(), test_the_reference_counts_no_binding_constant_its_best_fit_left_on_a_bound_of_the_box(), test_the_reference_cuts_a_one_ka_profile_at_the_plain_f_test_where_its_fit_pins_a_coefficient(), _axis(), _column_rank() (+21 more)

### Community 66 - "Sensitivity View Blocks"
Cohesion: 0.07
Nodes (20): _count_thresholds(), _ladder_by_paths(), test_a_case_that_is_exactly_nominal_is_failed_about_one_time_in_fifty(), test_a_coverage_rate_fails_only_when_the_draws_put_it_below_the_level(), test_a_coverage_rate_the_data_put_above_bradley_s_far_end_is_a_pass_called_conservative(), test_a_ladder_of_one_stage_is_one_look(), test_a_lower_limit_claim_is_the_same_rule_the_other_way_round(), test_a_test_at_the_5_per_cent_level_fails_only_when_it_rejects_too_often() (+12 more)

### Community 67 - "Validation Scenario IDs"
Cohesion: 0.07
Nodes (20): Dataset, _csv(), _multi_channel(), test_a_channel_switch_before_any_entry_keeps_placeholders(), test_a_channel_switch_keeps_the_concentrations_entered_and_takes_the_new_signals(), test_a_file_on_another_grid_is_refused_and_the_session_keeps_its_files(), test_a_multi_channel_file_takes_no_further_files(), test_a_real_ensight_export_opens_on_its_first_of_three_channels() (+12 more)

### Community 68 - "Validation Statistics Ladder"
Cohesion: 0.06
Nodes (4): ImportCheck, _problem_list(), Refusal, test_a_stopping_run_says_so_on_the_status_bar_and_not_its_counts()

### Community 69 - "EnSight File Reader"
Cohesion: 0.06
Nodes (12): export_stacked(), export_widget(), ExportRefused, _ext(), _screen_space_items_to_scene_space(), _widget_svg(), Overlay, species_groups() (+4 more)

### Community 70 - "Binding View Tests"
Cohesion: 0.10
Nodes (4): _caption(), _column(), SimulationView, _widget()

### Community 71 - "BMG Workbook Parser"
Cohesion: 0.07
Nodes (12): _extract_metadata(), _find_bmg_sheet(), _find_header_row(), is_bmg_workbook(), parse_bmg_workbook(), XlsxReader, TestBMGDetection, TestBMGParse (+4 more)

### Community 72 - "Fit and Import Actions"
Cohesion: 0.08
Nodes (18): Budget, budget_of(), BudgetRow, baseline_fit(), heatmap_result(), ranged_result(), shared_source_result(), sobol_result() (+10 more)

### Community 73 - "Jasco File Reader"
Cohesion: 0.08
Nodes (3): _count(), InputEntry, _kind_name()

### Community 74 - "Titration Simulation"
Cohesion: 0.07
Nodes (7): _sample_measurement_set(), TestDataAccess, TestImmutability, TestReplicaManagement, TestSetConcentrations, TestToAssay, TestWithActive

### Community 75 - "Input Uncertainty Controls"
Cohesion: 0.06
Nodes (11): SensitivityRunError, _Boundary, unexpected(), ProfileWorker, _release(), SensitivityWorker, test_worker_delivers_a_held_back_count_as_soon_as_a_cancel_is_seen(), run() (+3 more)

### Community 76 - "Saved Figure Tests"
Cohesion: 0.07
Nodes (21): AdditionDraws, lack_of_fit(), _noise_fraction(), _clopper_pearson(), _line_fit(), test_an_addition_error_of_zero_draws_the_reference_of_none(), test_lack_of_fit_is_the_hand_computed_f_on_a_two_by_four_toy(), test_lack_of_fit_judges_the_curve_against_the_scatter_within_a_replicate_not_between_them() (+13 more)

### Community 77 - "Reader Registry Protocol"
Cohesion: 0.07
Nodes (14): _more_sessions(), _settings_at_end(), session(), session(), test_add_files_adds_replicates_to_the_session_on_screen(), test_duplicate_opens_a_session_stating_everything_the_original_states_and_holding_no_results(), test_loading_into_a_new_session_and_choosing_no_file_leaves_the_sessions_as_they_were(), test_the_number_shortcuts_reach_the_sessions_in_order() (+6 more)

### Community 78 - "Measurements View"
Cohesion: 0.07
Nodes (9): gap(), _diamond_symbol(), _dotted(), _legend(), ProfileFigure, clear_names(), RegionFigure, _tag() (+1 more)

### Community 79 - "Plot Appearance Tests"
Cohesion: 0.07
Nodes (20): state_binding(), _tab_order(), test_a_condition_that_cannot_be_read_shows_no_number_under_input_uncertainty(), test_a_dye_alone_file_sets_the_signal_bounds_to_what_it_measured(), test_a_dye_alone_file_the_data_checks_refuse_is_named_with_the_refusal_itself(), test_a_stock_typed_in_its_field_reaches_the_fit_in_the_unit_shown(), test_each_bound_field_is_named_with_the_glossary_name_and_its_unit(), test_each_row_shows_its_own_problem_under_it() (+12 more)

### Community 80 - "Dilution Recovery Fitting"
Cohesion: 0.06
Nodes (16): dba_signal(), facts(), moved_series(), test_a_diluting_titrant_moves_the_series_and_dilutes_the_sample_by_the_volume_added(), test_a_row_of_stated_additions_carries_the_factor_each_interval_was_widened_by(), test_a_titration_without_addition_error_is_drawn_from_its_noise_stream_alone(), test_a_weighted_fit_reports_the_law_it_was_weighted_by(), test_an_addition_error_a_scenario_cannot_carry_is_refused() (+8 more)

### Community 81 - "Variable Projection Profiles"
Cohesion: 0.08
Nodes (7): DyeAloneAssay, bounds_from_dye_alone(), fit_linear_assay(), _dye_alone_assay(), TestChainedWorkflow, TestDyeAloneEndToEnd, TestDyeAloneFailFast

### Community 82 - "Graph CI Workflow"
Cohesion: 0.07
Nodes (21): nominal_value(), spec_fraction(), _axis_bounds(), _reported_sources(), sobol_jobs(), SobolJobs, _quantiles(), _record_designs() (+13 more)

### Community 83 - "Session Lifecycle Tests"
Cohesion: 0.09
Nodes (4): Header, _clear(), ConfidenceView, gap()

### Community 85 - "Build and Release Workflow"
Cohesion: 0.09
Nodes (4): _InputRow, _SourceRow, UncertaintyView, test_every_control_locks_while_a_run_reads_the_statement()

### Community 86 - "Confidence View Tests"
Cohesion: 0.09
Nodes (19): conflict_added(), conflict_p_value(), conflict_reference(), conflict_test(), _shift_operator(), _null_rejection_rates(), objective(), test_a_direction_the_data_cannot_see_is_no_evidence_for_or_against_the_inputs() (+11 more)

### Community 87 - "Uncertainty View Tests"
Cohesion: 0.05
Nodes (36): concurrency, group, env, ANTHROPIC_API_KEY, ANTHROPIC_MODEL, GRAPHIFY_NO_BACKUP, PYTHONHASHSEED, default (+28 more)

### Community 88 - "Session Export Actions"
Cohesion: 0.06
Nodes (35): runs-on, steps, strategy, jobs, build, publish_release, os, name (+27 more)

### Community 89 - "Addition Error Validation"
Cohesion: 0.10
Nodes (20): _additions_only_fit(), _aware_fit(), _profile(), _show(), _shown(), _split_fit(), test_a_closed_end_far_below_the_others_never_reads_zero(), test_a_constant_with_no_interval_is_named_beside_the_one_drawn() (+12 more)

### Community 90 - "Replica Signal Access"
Cohesion: 0.08
Nodes (5): get_step(), ZScoreReplicaFilter, _ms_with_outlier(), TestRegistry, TestZScoreReplicaFilter

### Community 91 - "Z-Score Replica Filter"
Cohesion: 0.10
Nodes (3): _in_file(), _grid(), TestRefusedData

### Community 93 - "CSV File Reader"
Cohesion: 0.19
Nodes (22): _ancestors(), _assert_revealed(), _callout_action(), _disturb(), _link(), _placeholder_concentrations(), _scroll_area(), _settle() (+14 more)

### Community 94 - "Plot Zoom Navigation"
Cohesion: 0.14
Nodes (8): prepare_plot_data(), _noisy_ms(), _per_replicate_record(), _simple_fit_result(), _simple_ms(), TestMeanFollowsTheFittedReplicates, TestPrepPlotDataFits, TestPrepPlotDataReplicas

### Community 95 - "Per-Replicate Fit Tests"
Cohesion: 0.09
Nodes (12): FitWorker, test_a_worker_failure_names_the_step_and_the_log(), test_a_fit_the_pipeline_refuses_is_reported_in_its_own_words(), raising(), _demo(), _fit(), fits(), _holding() (+4 more)

### Community 96 - "Imported Result Verification"
Cohesion: 0.11
Nodes (4): AdditionsEntry, UncertaintyForm, test_an_assay_with_no_association_constant_states_nothing_and_says_why(), test_the_inputs_are_the_assays_perturbable_inputs_named_as_every_report_names_them()

### Community 98 - "Tab-Separated Reader Writer"
Cohesion: 0.12
Nodes (13): _assay(), _binary_free_host(), _competitive_free_host(), balance(), _decades_off(), _dye_signal(), _generate(), _stepwise_free_ligand() (+5 more)

### Community 99 - "Fit Results View"
Cohesion: 0.08
Nodes (14): help_off_screen(), _plain(), test_each_settings_side_panel_is_explained_in_its_section(), test_every_link_to_the_help_raises_the_one_window_at_its_section(), test_every_section_uses_one_heading_convention(), test_every_section_with_a_demo_plot_ends_on_its_demo_ida_example(), test_no_help_opens_as_a_modal_dialog_with_its_own_buttons(), test_the_binding_model_section_follows_the_model_chosen() (+6 more)

### Community 100 - "Main Window Views"
Cohesion: 0.09
Nodes (17): FitCancelled, watchful_fit(), run(), watchful_sensitivity(), run(), window(), dialogs(), watchful_profile() (+9 more)

### Community 101 - "Results File Provenance Checks"
Cohesion: 0.09
Nodes (28): Binding model view, Fit results view, Help window, Input-aware, Input uncertainty view, Inputs as entered, Ka confidence view, Measurements view (+20 more)

### Community 102 - "Session Model Consistency Tests"
Cohesion: 0.11
Nodes (5): extract_concentrations_from_file(), read_raw_concentrations(), save_concentration_vector(), TestConcentrationRoundTrip, TestExtractConcentrations

### Community 103 - "Parameter Summary Reporting"
Cohesion: 0.11
Nodes (13): load_measurements_multi(), _jasco(), test_channel_file_rejected(), test_duplicate_stems_disambiguated(), test_empty_paths_raises(), test_heterogeneous_declared_units_converted_before_stack(), test_mismatched_grid_rejected(), test_mismatched_point_counts_rejected() (+5 more)

### Community 104 - "Background Sensitivity Runner"
Cohesion: 0.11
Nodes (14): _bootstrap_ratios(), _flatness(), _read_share(), objective(), replicate_scatter(), _scatter(), _scatter_sums(), _scattering_points() (+6 more)

### Community 106 - "Measurement Identity Keys"
Cohesion: 0.14
Nodes (4): JascoReader, _minimal_jasco(), TestParsing, TestSniffing

### Community 107 - "Concentration Data Validation"
Cohesion: 0.12
Nodes (13): _open_menu(), _point_at(), render(), _settle(), _snapshot(), _wait(), test_a_pointer_with_no_plot_on_screen_is_refused(), test_a_render_at_a_scale_has_that_many_device_pixels_per_logical_pixel() (+5 more)

### Community 108 - "Multi-File Replicate Loading"
Cohesion: 0.13
Nodes (3): BindingView, _caption(), _ConditionRow

### Community 109 - "Fit Result Serialization"
Cohesion: 0.11
Nodes (4): PlotAppearanceView, body(), _widget(), test_no_view_raises_and_each_draws_once()

### Community 110 - "Empty States and Demo"
Cohesion: 0.14
Nodes (4): Knob, _three_figures(), unit_text(), _KnobRow

### Community 112 - "Slider Knob Scaling"
Cohesion: 0.10
Nodes (5): MeasurementReader, ResultWriter, _as_float(), get_writer(), register_writer()

### Community 113 - "GUI Layout Rule Checks"
Cohesion: 0.13
Nodes (15): rows(), replicate_outliers(), q_min(), _separate_titrations(), test_the_replicate_test_keeps_separate_titrations_whose_own_additions_move_them_apart(), _replicate_projection(), _replicates(), test_a_replicate_that_needs_another_ka_is_excluded_by_name() (+7 more)

### Community 114 - "GUI Render Test Helpers"
Cohesion: 0.08
Nodes (24): Test-suite pass: brief, Defect found on the way policy, Runtime minimised, never capped, R5 serial timing run, test_the_command_renders_every_reference_screen_in_both_themes, Test-suite plan (plan.md), Part 1 — the core test map, core_test_map.csv (+16 more)

### Community 116 - "Simulation View"
Cohesion: 0.09
Nodes (8): DesignStyle, icon(), pixmap(), svg(), _app_icon_path(), start_application(), fusion(), test_every_icon_is_valid_svg()

### Community 117 - "Simulation Plots and Overlay"
Cohesion: 0.10
Nodes (3): test_the_help_examples_are_the_numbers_demo_ida_shows(), session_model(), test_a_copy_of_a_session_carries_its_simulation_settings()

### Community 118 - "Sensitivity Worker Processes"
Cohesion: 0.12
Nodes (10): checks(), dialogs(), _ScriptedCheck, _settle(), _SlowToEnd, test_a_check_that_reported_is_deleted_only_once_its_thread_has_ended(), test_a_finished_check_lets_go_of_itself_and_not_of_the_check_that_replaced_it(), test_asking_for_a_check_while_one_is_running_says_so() (+2 more)

### Community 120 - "Fit Cancellation Test Stubs"
Cohesion: 0.13
Nodes (5): describe(), describe_log10(), fmt_log10(), test_a_log10_reading_is_never_written_coarser_than_the_spread_beside_it(), TestDescribe

### Community 121 - "Sensitivity Export Fixtures"
Cohesion: 0.10
Nodes (12): _count_runs(), _covariance_root(), _draw_added(), runs_test(), test_only_the_shape_of_the_runs_covariance_matters_and_a_wrong_one_is_refused(), test_runs_test_holds_its_level_on_a_fitted_curve_and_sees_a_systematic_deviation(), rejection(), test_runs_test_knows_that_a_fitted_offset_makes_the_signs_alternate() (+4 more)

### Community 122 - "Session Model Rule Tests"
Cohesion: 0.12
Nodes (14): perturb_titrant(), test_a_split_interval_draws_its_stretches_under_a_cut_off_that_steps(), test_the_binding_model_help_points_at_the_view_the_uncertainties_are_entered_in(), _in_cuvette(), test_a_falling_series_cannot_be_sequential_and_the_refusal_names_the_point(), test_additions_without_error_leave_the_series_bit_for_bit(), test_equal_sequential_aliquots_accumulate_as_a_random_walk(), test_separate_samples_with_a_stock_are_each_their_own_volume() (+6 more)

### Community 123 - "Uncertainty Budget Validation"
Cohesion: 0.12
Nodes (8): _format_of(), _from_file(), _make_ms(), _slice_channel(), SourceFile, _unit_token(), _unreadable(), open_plate()

### Community 124 - "Replicate Outlier Detection"
Cohesion: 0.11
Nodes (6): concentration_problem(), at(), _molar_text(), _no_measurements(), _whose(), InvalidData

### Community 125 - "Update Check and Download"
Cohesion: 0.10
Nodes (4): DownloadWorker, _os_label(), _pick_asset(), UpdateAvailableDialog

### Community 126 - "Download Worker Dialog"
Cohesion: 0.10
Nodes (10): _cut_interval(), _interval(), edge(), _read_steps(), halve(), test_a_gap_in_the_accepted_ka_values_is_reported_as_a_split_interval(), test_a_gap_between_two_accepted_points_where_the_cut_off_steps_makes_the_interval_split(), test_an_accepted_stretch_that_begins_where_the_cut_off_steps_up_is_inside_the_interval() (+2 more)

### Community 127 - "Session Copy and Cancellation"
Cohesion: 0.14
Nodes (9): export_batch(), ExportableArtefact, dialog(), _raise(), test_a_folder_that_cannot_be_made_is_said_in_plain_words(), test_export_batch_collects_exceptions_and_continues(), test_the_failures_of_a_batch_are_said_in_plain_words(), _write_text() (+1 more)

### Community 128 - "Unit Display Formatting"
Cohesion: 0.13
Nodes (4): is_newer(), newest_release(), test_a_beta_build_is_offered_the_newest_published_release_beta_or_stable(), TestIsNewer

### Community 129 - "Analysis Configuration and Simulation"
Cohesion: 0.17
Nodes (11): _button(), _offered_folders(), _on_screen(), test_a_save_offers_the_folder_of_the_data_it_was_made_from(), test_every_empty_view_offers_load_data_and_the_demo_and_draws_no_bare_axes(), test_no_view_says_there_is_no_analysis_while_it_runs(), test_no_view_says_there_is_no_fit_while_the_fit_runs(), test_the_demo_action_loads_and_fits_in_the_same_session() (+3 more)

### Community 130 - "Validation Check Rows"
Cohesion: 0.18
Nodes (14): _data(), _holding(), _state(), test_a_cancelled_fit_leaves_the_previous_result_as_it_was(), test_a_condition_hides_the_fit_once_its_edit_is_finished_and_setting_it_back_shows_it_again(), test_a_fit_that_cannot_start_says_why(), test_a_fit_that_needs_a_refit_is_marked_out_of_date_everywhere(), test_adding_files_to_a_session_with_no_data_keeps_the_results_it_holds() (+6 more)

### Community 132 - "Dropdown Widget"
Cohesion: 0.21
Nodes (4): GDAAssay, TestGDAQuantityConditions, _gda(), TestGDAFailFast

### Community 133 - "Session Data and Replicates"
Cohesion: 0.15
Nodes (5): get_reader(), register_reader(), isolated_registry(), TestRegistry, TestDispatch

### Community 135 - "Dilution Conditions"
Cohesion: 0.11
Nodes (11): Dead code: BaseAssay.residuals, sum_squared_residuals, params_to_dict, Verdict: remove, Checks on a pull request, No force option rule, Stage 4 — one PR per module, _live_texts(), test_no_live_text_names_machinery_the_app_does_not_have(), test_the_architecture_table_names_every_pipeline_module() (+3 more)

### Community 139 - "Units and Fit Pipeline Design"
Cohesion: 0.11
Nodes (10): run(), made_on(), _deliver_sensitivity(), test_a_bound_that_cannot_be_read_hides_the_fit(), test_a_sensitivity_run_is_hidden_and_shown_on_its_own_record(), test_a_sensitivity_run_is_hidden_by_a_bound_or_the_replicate_mode_its_baseline_was_not_fitted_under(), test_changing_an_uncertainty_hides_the_sensitivity_run_it_was_drawn_from(), _type_bound() (+2 more)

### Community 140 - "Fit Worker Cleanup Tests"
Cohesion: 0.18
Nodes (11): _cue(), _fitted(), _same(), session(), test_fit_results_and_plot_appearance_draw_one_plot_whatever_the_replicate_display(), test_measurements_draws_the_same_points_raw_with_no_curve(), test_measurements_names_the_fitted_value_and_opens_fit_results(), test_the_cue_is_gone_while_a_fit_runs() (+3 more)

### Community 141 - "Plain Text Labels"
Cohesion: 0.13
Nodes (17): Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save), Pint units audit, au = [signal] dimension fix, core/units.py (reference), core/pipeline/fit_pipeline.py (reference), core/optimizer/scaling.py _scale_factor (reference), test_registry_units.py (reference), Pint practical reference (+9 more)

### Community 143 - "Budget Validation Cases"
Cohesion: 0.15
Nodes (8): test_a_pooling_row_carries_the_three_intervals_its_table_reads(), test_a_row_without_a_reference_carries_the_keys_of_the_question_it_was_asked(), test_a_single_titration_agreement_row_is_the_unweighted_comparison(), test_the_weighted_reference_places_the_weighted_engine_s_edges(), agreement_row(), pooling_row(), _row(), work()

### Community 144 - "Conditional Fit Results Tests"
Cohesion: 0.13
Nodes (15): DBA host-to-dye titration data, Dye-alone calibration data, GDA titration data, IDA titration data, Data meta data readme, Dye-alone linear fit results, SupraSimFit design system, One meaning per colour principle (+7 more)

### Community 145 - "Datasets and Design System"
Cohesion: 0.15
Nodes (15): Eight paper claims, Five tolerances with scientific meaning, What stays unchanged, BI-1 Bit-for-bit equality (path with nothing stated), CI-12 Interval on noise-free data, Claims of the paper and their support, Core property catalogue (properties.md), FT-2 Global minimum is found (+7 more)

### Community 146 - "Parameter Kinds and Binding Constants"
Cohesion: 0.13
Nodes (5): test_choosing_a_model_in_its_menu_reaches_the_session(), test_before_any_fit_the_view_says_what_to_do_with_the_platform_s_shortcut(), test_before_any_fit_the_view_says_what_to_do_with_the_platform_s_shortcut(), test_an_assay_with_no_association_constant_offers_no_analysis_and_says_why(), test_before_any_run_the_view_says_what_to_do_with_the_platform_s_shortcut()

### Community 148 - "Files Table Widget"
Cohesion: 0.14
Nodes (8): average_fit(), dialogs(), diluted_fit(), diluted_fitted(), fit(), fitted(), slow_fit(), fake()

### Community 151 - "Input-Aware Documentation Tests"
Cohesion: 0.20
Nodes (4): fmt_interval_html(), fmt_interval_plain(), _interval_text(), TestFmtInterval

### Community 154 - "Titration Plot Widget"
Cohesion: 0.19
Nodes (8): _independent_one_ka_excess(), excess(), solve(), test_a_gap_inside_one_search_cell_is_reported_as_the_fixed_input_interval_reports_it(), test_an_accepted_stretch_inside_one_search_cell_extends_the_interval_as_far_as_the_fixed_input_one(), test_an_accepted_stretch_past_a_step_of_the_cut_off_is_inside_the_input_aware_interval_too(), _vanishing(), _grid_projection()

### Community 158 - "Word-Breaking Label"
Cohesion: 0.24
Nodes (7): export_results(), import_appearance(), import_results(), _read_results_file(), test_a_results_file_carries_the_appearance_to_the_session_that_imports_it(), test_a_results_file_keeps_its_results_beside_the_appearance(), test_a_results_file_without_an_appearance_leaves_the_session_s_own()

### Community 159 - "Fit Config Serialization"
Cohesion: 0.27
Nodes (8): _broken(), _export_batch(), _export_plot(), _export_raw_data(), _import_results(), _load_vector(), _measured(), test_a_failure_said_in_a_generic_sentence_leaves_its_traceback_in_the_log()

### Community 160 - "Result Mismatch Notes"
Cohesion: 0.18
Nodes (11): evidence/scripts/attribution.py, docs/testing/evidence/data/, Functions no test calls, core/pipeline/sensitivity.py::_init_worker, line_tests.npz tests × statements matrix, Mutation testing with mutmut (dropped), What was not measured, R2 per-test coverage run (+3 more)

### Community 161 - "Conditions Form Layout"
Cohesion: 0.24
Nodes (3): _escape(), fmt_shift(), TestFmtShift

### Community 162 - "Render Harness Tests"
Cohesion: 0.22
Nodes (3): _one_figure(), one_step_sentence(), TestOneStepSentence

### Community 163 - "Fit Refusal Messages"
Cohesion: 0.18
Nodes (6): build_artefacts(), _write_raw_txt(), _write_results_csv(), _write_results_json(), _write_results_txt(), test_save_plot_follows_the_ka_confidence_plot_not_the_held_fit()

### Community 165 - "Simulated Truth Conditions"
Cohesion: 0.25
Nodes (3): _Accepter, _Fallback, _Rejecter

### Community 166 - "Plot Zoom and Pan"
Cohesion: 0.20
Nodes (5): addition_noise_covariance(), residual_space(), test_the_runs_reference_reads_the_noise_beside_the_additions_where_the_fit_leaves_it(), test_with_no_fitted_column_the_misfit_references_remove_nothing(), _tight_binding()

### Community 168 - "Test Store Fixtures"
Cohesion: 0.20
Nodes (4): store(), results(), code_copy(), results()

### Community 170 - "Interval Widening Reasons"
Cohesion: 0.33
Nodes (6): verdict(), _conflict(), _misfit(), test_holm_holds_the_chance_of_a_false_finding_at_the_level_where_two_raw_tests_exceed_it(), test_the_verdict_judges_the_misfit_and_the_conflict_together_by_holm(), test_the_verdict_without_a_test_or_without_varying_inputs()

### Community 171 - "Parameter Bound Entry"
Cohesion: 0.22
Nodes (4): _nearer_bound(), _rest_on_bounds(), test_a_constant_rests_on_its_bound_only_where_the_objective_there_is_no_higher_than_where_the_search_stopped(), rest()

### Community 174 - "Error Warning Handling"
Cohesion: 0.33
Nodes (4): _heatmap(), _ida_ms(), test_a_run_is_not_refused_because_the_interval_of_a_fit_would_be(), test_the_run_starts_from_the_fit_at_the_inputs_as_entered()

### Community 175 - "Side Panel Label Width"
Cohesion: 0.25
Nodes (4): _Emitter, test_a_slot_that_raises_is_said_once_and_logged(), refresh(), test_an_error_while_the_warning_is_open_is_logged_without_a_second_dialog()

### Community 177 - "Plot Export Components"
Cohesion: 0.25
Nodes (4): _cancelled(), _evaluate(), _tally(), SessionSettings

### Community 178 - "Stepwise Assay Registration"
Cohesion: 0.25
Nodes (5): figure_head(), PlotHeader, PlotNavigation, Plots (Design §7), Saved figure

### Community 179 - "DBA Forward Model Tests"
Cohesion: 0.32
Nodes (4): pytest_collection_finish(), pytest_runtest_protocol(), _subclasses(), _traced()

### Community 181 - "Project Docs and References"
Cohesion: 0.29
Nodes (4): _alike(), conflict_note(), _conflict_text(), _verdict_text()

### Community 184 - "Data Load Integrity Tests"
Cohesion: 0.25
Nodes (5): _fitted(), _svg_text(), test_a_saved_fit_carries_the_legend_the_curve_and_the_summary(), test_measurements_saves_the_raw_titration_with_its_legend_and_no_fit(), _write()

### Community 187 - "Data Fingerprint and Refusals"
Cohesion: 0.25
Nodes (5): _ka_by_call(), fit(), _power_law(), fit(), fit()

### Community 188 - "Profile Interval Literature"
Cohesion: 0.29
Nodes (3): _addition_errors(), _point_totals(), _truth()

### Community 191 - "On-Bound Estimate Display"
Cohesion: 0.29
Nodes (7): SupraSimFit Readme, data/Readme.md (reference), docs/scientific-summary.md (reference), Sinn et al. 2019 CB8 indicator-displacement assay, Sinn et al. 2020 guest-displacement assay, SupraSimFit desktop app, validation/README.md (reference)

### Community 194 - "Replicate Noise Variance"
Cohesion: 0.29
Nodes (3): _drawn_text(), test_each_axis_text_size_is_one_even_step_up_at_one_weight(), test_the_x_axis_title_of_a_saved_figure_is_whole_at_every_size()

### Community 199 - "Stepwise Release Precision"
Cohesion: 0.33
Nodes (6): Bates & Watts 1988, F-test profile interval, Hodges & Sargent 2001, Input-aware penalised profile interval, Raue et al. 2009, Signal coefficient degeneracy

### Community 200 - "Solver Speciation Robustness Tests"
Cohesion: 0.33
Nodes (6): Contradictions found (code vs catalogue), BI-1 Bit-for-bit equality, tests/CLAUDE.md, core/pipeline/varpro.py Projection, Weights of one compared with themselves (varpro.py:709), Measurement writers lose replicate names (IO-9, SM-5)

### Community 202 - "Validation Seed Ladder"
Cohesion: 0.33
Nodes (3): test_changing_a_shared_source_hides_the_fit_and_names_it(), _state_shared_source(), test_the_analysis_is_refused_while_a_shared_source_applies_to_one_input()

### Community 203 - "Binding Constant Profiles"
Cohesion: 0.33
Nodes (3): _figures(), margins(), test_every_saved_figure_has_the_one_margin_round_its_head_and_plots()

### Community 205 - "Simulated Data Export"
Cohesion: 0.33
Nodes (3): previous_release(), row(), work()

### Community 209 - "Parameter Name Formatting"
Cohesion: 0.40
Nodes (5): Validation README, fit_measurement_set, Seed ladder 100→200→400, validation.criteria.ladder_operating_characteristic, Result store (code-hashed jsonl)

### Community 211 - "Input Error Quantiles"
Cohesion: 0.50
Nodes (4): Dilution of fixed totals, Scaling identity of elasticities, Sobol' 2001, Sobol' variance decomposition

### Community 212 - "Misfit and Conflict Tests"
Cohesion: 0.50
Nodes (4): ASDSE/SupraSimFit#66, NL-5 Share recovers noise shape (rate), E. The noise law (NL-1–NL-8), I. Model checking (DG-1–DG-8)

### Community 218 - "Diagnostic P-Values"
Cohesion: 0.67
Nodes (3): Input conflict statistic, Lack-of-fit F test and runs test, Holm-combined verdict

### Community 219 - "Slider Value Setting"
Cohesion: 0.67
Nodes (3): Hadi & Simonoff 1993, Replicate forward search and Cochran test, Replicates averaged, not pooled

### Community 220 - "Session Views Package"
Cohesion: 0.67
Nodes (3): ASDSE/SupraSimFit#65, K. Simulation (SM-1–SM-6), SM-6 Simulation predicts precision

### Community 225 - "Profile Reading Drawing"
Cohesion: 0.67
Nodes (3): for_key(), accepts(), accepts()

## Ambiguous Edges - Review These
- `Variable projection fit` → `Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save)`  [AMBIGUOUS]
  docs/fitting_workflow.jpg · relation: conceptually_related_to

## Knowledge Gaps
- **93 isolated node(s):** `uv`, `fitting-app`, `Bradley, Robustness? (1978)`, `Buehler, Some validity criteria for statistical inferences (1959)`, `SimulationForm` (+88 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3980 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **100 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AssayType` connect `Validation Store Tests` to `Error Model Sources`, `Assay Module Definitions`, `Reference Screen Rendering`, `Fit Diagnostics Statistics`, `Dropdown Widget`, `Linearised Projected Fits`, `Input-Aware Fitting`, `Validation Check Rows`, `Results CSV Export`, `Button and Checkbox Widgets`, `Hidden Fits Tests`, `Fit Worker Cleanup Tests`, `Variance Budget Computation`, `Budget Validation Cases`, `Joint Confidence Region`, `Ka Profile Intervals`, `Parameter Kinds and Binding Constants`, `Noise Law Model`, `Data Preprocessing Pipeline`, `Per-Replicate Fit Recovery`, `DBA Assay Model`, `Error Model Entry Form`, `Base Assay Class`, `Ensemble Statistics and Metrics`, `Path Problem Geometry`, `Dataset Loading`, `Shared and Addition Errors`, `1:2 Host-Guest Assay`, `Validation Data Generation`, `Ka Grid Intervals`, `Measurement Set Tests`, `Plot Export Components`, `Session Editing and Status`, `Confidence View`, `GUI Layout Tests`, `Session Fit and Export Actions`, `Session Display State`, `Data Load Integrity Tests`, `Binding Form Model`, `Interval Chart Widget`, `Fit and Import Actions`, `Reader Registry Protocol`, `Plot Appearance Tests`, `Variable Projection Profiles`, `Addition Error Validation`, `CSV File Reader`, `Per-Replicate Fit Tests`, `Imported Result Verification`, `Concentration Vector IO`, `Fit Results View`, `Help Window Text`, `Fit Result Serialization`, `GUI Layout Rule Checks`, `Session Model Rule Tests`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 200 inferred relationships involving `AssayType` (e.g. with `BaseAssay` and `DBAAssay`) actually correct?**
  _`AssayType` has 200 INFERRED edges - model-reasoned connections that need verification._
- **What connects `uv`, `fitting-app`, `Bradley, Robustness? (1978)` to the rest of the system?**
  _93 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Error Model Sources` be split into smaller, more focused modules?**
  _Cohesion score 0.013129689174705252 - nodes in this community are weakly interconnected._
- **Why does `MeasurementSet` connect `Reference Screen Rendering` to `Error Model Sources`, `Validation Check Rows`, `Fit Diagnostics Statistics`, `Linearised Projected Fits`, `Input-Aware Fitting`, `Button and Checkbox Widgets`, `Menu and Popover Painting`, `Variance Budget Computation`, `Shared Error Sources`, `Joint Confidence Region`, `Ka Profile Intervals`, `Files Table Widget`, `Profile Likelihood Fitting`, `Measurement Set Container`, `Plot Appearance Settings`, `Parameter Summary Formatting`, `Fit Config Serialization`, `Base Assay Class`, `Dataset Loading`, `1:2 Host-Guest Assay`, `Error Warning Handling`, `Session Fit and Export Actions`, `Binding Conditions Entry`, `Session Display State`, `Validation Run Jobs`, `Validation Scenario IDs`, `Validation Statistics Ladder`, `Validation Code Hashing`, `Titration Simulation`, `Input Uncertainty Controls`, `Plot Appearance Tests`, `Replica Signal Access`, `Z-Score Replica Filter`, `CSV File Reader`, `Plot Zoom Navigation`, `Per-Replicate Fit Tests`, `Parameter Summary Reporting`, `Concentration Grid Editing`, `Uncertainty Budget Validation`, `Replicate Outlier Detection`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Are the 34 inferred relationships involving `ErrorModel` (e.g. with `FitConfig` and `reports_conditional()`) actually correct?**
  _`ErrorModel` has 34 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Variable projection fit` and `Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._