# Graph Report - SupraSimFit  (2026-12-03)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 9485 nodes · 26079 edges · 272 communities (169 shown, 103 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 2418 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ec5c0ae4`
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
- Concentration Grid Editing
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
- Main Window Tests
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
- Documentation Currency Tests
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
- Stepwise Reference Solve
- Dialog Recording Fixtures
- Stepwise Release Precision
- Solver Speciation Robustness Tests
- Validation Code Hashing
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
- Replicate Outlier Detection
- Tooling Configuration
- Weak Second Step Design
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
- Ka Acceptance Interval
- Profile Curve Rendering
- App Theme Source
- App Window Theme
- Titration Plot Contents
- Fit Goodness Metrics
- Binding Constant Spread
- Error Budget Spread
- Ka Sample Histogram
- Binned Ka Samples
- Widgets Package
- Fitting App
- fitting-app
- Tryptamine expected FL test data
- before-after check

## God Nodes (most connected - your core abstractions)
1. `ErrorModel` - 243 edges
2. `MeasurementSet` - 232 edges
3. `AssayType` - 227 edges
4. `FitConfig` - 217 edges
5. `InputSpec` - 212 edges
6. `FitResult` - 202 edges
7. `SessionModel` - 200 edges
8. `Projection` - 193 edges
9. `Theme` - 193 edges
10. `IDAAssay` - 157 edges

## Surprising Connections (you probably didn't know these)
- `curve()` --calls--> `Curve`  [INFERRED]
  tests/unit/gui/test_results.py → gui/confidence.py
- `test_a_duplicate_session_takes_the_appearance_of_the_one_it_copies()` --uses--> `Change`  [INFERRED]
  tests/unit/gui/test_plot_appearance.py → gui/session_model.py
- `test_setting_an_appearance_says_so_once_and_setting_it_again_says_nothing()` --uses--> `Change`  [INFERRED]
  tests/unit/gui/test_plot_appearance.py → gui/session_model.py
- `test_the_settings_show_what_the_mode_needs_and_lock_during_a_run()` --uses--> `SensitivityMode`  [INFERRED]
  tests/unit/gui/test_sensitivity_view.py → core/pipeline/sensitivity.py
- `scores_off_by()` --indirect_call--> `released()`  [INFERRED]
  tests/unit/test_released_results.py → gui/main_window.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Ka confidence interval construction** — docs_scientific_summary_f_test_interval, docs_scientific_summary_design_effect, docs_scientific_summary_input_aware_interval, docs_scientific_summary_one_step_pretest, docs_scientific_summary_noise_law [EXTRACTED 0.85]
- **How a validation rate is judged** — validation_readme_bradley_criterion, validation_readme_clopper_pearson, validation_readme_ladder, validation_readme_operating_characteristic, validation_readme_ladder_operating_characteristic [EXTRACTED 0.85]
- **Saved figure export pipeline** — docs_design_design_saved_figure, docs_design_design_export_stacked, docs_design_design_export_widget, docs_design_design_figure_head [EXTRACTED 0.90]
- **Model checking verdict combining misfit and conflict tests** — docs_scientific_summary_verdict, docs_scientific_summary_lack_of_fit, docs_scientific_summary_conflict_statistic, docs_scientific_summary_input_aware_interval [EXTRACTED 0.90]
- **Example assay datasets** — data_dba_system_host_to_dye, data_gda_system, data_ida_system, data_dye_alone [INFERRED 0.80]
- **Checks fit through the interface's own calls** — validation_readme_fit_measurement_set, validation_readme_fit_measurement_set_per_replica, validation_readme_fit_profile [INFERRED 0.80]

## Communities (272 total, 103 thin omitted)

### Community 0 - "Error Model Sources"
Cohesion: 0.01
Nodes (140): rejections(), FitResult, input_name(), _binding_constant_keys(), fit_replica_ids(), input_replica_ids(), parameters_on_bound(), ParameterSummary (+132 more)

### Community 1 - "Assay Module Definitions"
Cohesion: 0.01
Nodes (124): aware(), dba_signal(), moved_series(), test_a_diluting_titrant_moves_the_series_and_dilutes_the_sample_by_the_volume_added(), test_a_row_of_stated_additions_carries_the_factor_each_interval_was_widened_by(), test_a_titration_without_addition_error_is_drawn_from_its_noise_stream_alone(), test_an_addition_error_a_scenario_cannot_carry_is_refused(), test_each_replicate_is_measured_on_its_own_series_of_additions() (+116 more)

### Community 2 - "Reference Screen Rendering"
Cohesion: 0.02
Nodes (102): IDAAssay, MeasurementSet, fit_measurement_set(), FitConfig, _replicate_rows(), _resolve_bounds(), fit_profile(), JointRegion (+94 more)

### Community 3 - "Fit Diagnostics Statistics"
Cohesion: 0.02
Nodes (14): ProfileSet, _count(), _edit(), edit(), _problem_list(), Refusal, SessionModel, SessionSettings (+6 more)

### Community 4 - "Theme and Figure Painting"
Cohesion: 0.02
Nodes (54): BaseAssay, create_dba_dye_to_host(), create_dba_host_to_dye(), AssayMetadata, get_metadata(), list_assay_types(), apply_preprocessing(), calculate_fit_metrics() (+46 more)

### Community 5 - "Linearised Projected Fits"
Cohesion: 0.02
Nodes (61): Screen, appearance(), theme(), _add_grid_line(), apply_plot_theme(), axis_box(), fit_line(), _follow_ticks_with_grid() (+53 more)

### Community 6 - "Input-Aware Fitting"
Cohesion: 0.02
Nodes (71): ParamKind, projectable(), Amount, binding_constants(), _bound_text(), ConditionEntry, _dye_alone_help(), dye_alone_keys() (+63 more)

### Community 7 - "IDA Assay Fitting Pipeline"
Cohesion: 0.02
Nodes (89): _flatness(), noise_law(), NoiseBasis, NoiseLaw, _read_share(), objective(), _scatter_sums(), _scattering_points() (+81 more)

### Community 8 - "Export Multiple Dialog"
Cohesion: 0.03
Nodes (86): ErrorModel, estimated_fit_count(), estimated_model_solves(), run_sensitivity(), SensitivityConfig, SensitivityMode, test_fitted_constants_follow_the_concentration_unit(), _heatmap() (+78 more)

### Community 9 - "Input Uncertainty Specs"
Cohesion: 0.04
Nodes (85): export_results_csv(), diagnostic_cells(), ends(), number(), _csv_rows(), _diluted_shared_result(), _input_aware_result(), _law() (+77 more)

### Community 10 - "Results CSV Export"
Cohesion: 0.03
Nodes (47): _edges(), _fixed_inputs(), cut(), reported(), result(), FittedParameters, _ka_grid(), _ka_text() (+39 more)

### Community 11 - "Sensitivity Result Formatting"
Cohesion: 0.03
Nodes (82): ProfileResult, KaInterval, _bump_profile(), _conflicted(), _crossings(), _pixel(), stepped(), test_a_constant_its_bounds_fix_has_no_profile_plot() (+74 more)

### Community 12 - "Button and Checkbox Widgets"
Cohesion: 0.03
Nodes (67): addition_noise_covariance(), AdditionDraws, _bootstrap_ratios(), conflict_added(), conflict_p_value(), conflict_reference(), conflict_test(), _count_runs() (+59 more)

### Community 13 - "Hidden Fits Tests"
Cohesion: 0.03
Nodes (85): hg2_signal(), rows(), _cochran_limit(), replicate_outliers(), q_min(), _assay(), _compensated_bounds(), _compensated_hg2() (+77 more)

### Community 14 - "Menu and Popover Painting"
Cohesion: 0.03
Nodes (76): _diagnose(), at_edge(), AwareProfile, AwareResult, conflict(), fit_jacobian(), input_aware(), _input_directions() (+68 more)

### Community 15 - "Variance Budget Computation"
Cohesion: 0.03
Nodes (47): H2GAssay, HG2Assay, dba_signal(), gda_signal(), h2g_signal(), linear_signal(), assert_within_tolerance(), dba_clean() (+39 more)

### Community 16 - "Fit Result Container"
Cohesion: 0.03
Nodes (24): AxisScale, Button, Figure, _focus_in(), hide_title_text(), PaintedNote, PaintedText, primary_button() (+16 more)

### Community 17 - "Joint Confidence Region"
Cohesion: 0.04
Nodes (17): simulate_signal(), two_part_sd(), Grid, Noise, SimulationForm, SimulationProblem, assay_class(), test_a_single_replicate_or_a_lawless_overlay_is_refused_in_plain_words() (+9 more)

### Community 18 - "Ka Profile Intervals"
Cohesion: 0.04
Nodes (49): _all_valid(), _competitive_free_host(), _competitive_speciation(), _competitive_species_grid(), competitive_species_point(), dba_species(), h2g_species(), hg2_species() (+41 more)

### Community 19 - "Painted Text and Axes"
Cohesion: 0.03
Nodes (45): Budget, budget_of(), BudgetRow, _density_ratio(), elasticities(), elasticity_perturbations(), homogeneity_sum(), homogeneity_tolerance() (+37 more)

### Community 20 - "Noise Law Model"
Cohesion: 0.04
Nodes (54): InputSpec, SpecKind, specs_from_dict(), restate(), test_no_view_says_there_is_no_analysis_while_it_runs(), TestStatedUncertainty, _state_an_uncertainty(), test_the_fit_is_given_the_uncertainties_stated_in_the_panel() (+46 more)

### Community 21 - "Simulation Settings"
Cohesion: 0.03
Nodes (47): axis_reaches_zero(), AnalysisForm, _conflicted(), _heatmap(), _plain(), test_a_conflict_of_the_fit_is_said_about_the_inputs_together(), test_a_fixed_seed_must_be_a_whole_number_the_analysis_accepts(), test_a_heatmap_axis_reaching_zero_at_its_span_blocks_the_run_naming_it_and_the_span() (+39 more)

### Community 22 - "Profile Likelihood Fitting"
Cohesion: 0.05
Nodes (58): _assert_back(), _assert_hidden(), _curves(), _data(), _deliver(), _diluted_session(), _import(), _numbers() (+50 more)

### Community 23 - "Measurement Set Container"
Cohesion: 0.05
Nodes (19): _focus_ring(), _menu_command(), menu_html(), _menu_separator(), MenuColumns, MenuRow, paint_popover(), paint_raised() (+11 more)

### Community 24 - "Card and Label Widgets"
Cohesion: 0.04
Nodes (42): test_the_misfit_rate_is_named_by_the_test_that_ran(), test_a_verdict_that_blames_the_model_the_inputs_or_both_is_a_false_alarm_on_good_data(), test_the_replicate_metrics_count_a_fit_that_lost_a_clean_replicate_once(), test_the_reported_coverage_is_read_by_the_largest_entry_error_and_never_judged(), addition_coverage(), addition_misfit(), addition_misstated(), agreement() (+34 more)

### Community 25 - "Budget and Analysis Form"
Cohesion: 0.04
Nodes (38): AdditionError, constraints(), InputConstraint, shared_key(), SharedSource, source_problems(), specs_to_dict(), validate() (+30 more)

### Community 26 - "Validation Table Tests"
Cohesion: 0.04
Nodes (56): gda_species(), test_the_readout_reads_the_profile_between_the_drawn_points(), test_a_source_common_to_every_concentration_widens_the_interval_by_its_own_sigma(), edge(), penalised(), test_a_split_interval_draws_its_stretches_under_a_cut_off_that_steps(), test_both_readings_share_one_axis_so_the_depth_between_their_best_fits_shows(), test_holm_holds_the_chance_of_a_false_finding_at_the_level_where_two_raw_tests_exceed_it() (+48 more)

### Community 27 - "Data Preprocessing Pipeline"
Cohesion: 0.05
Nodes (43): fake_run(), state_dilution(), _deliver_sensitivity(), _load(), _session(), _settle(), _start(), _state_shared_source() (+35 more)

### Community 28 - "Plot Appearance Settings"
Cohesion: 0.04
Nodes (26): badge(), Callout, canvas_section(), card_edge(), card_fill(), _card_rule(), copyable(), EmptyState (+18 more)

### Community 29 - "Parameter Summary Formatting"
Cohesion: 0.05
Nodes (18): density(), _on_one_path(), _one_step_p(), _Point, _Problem, held(), held(), stacked() (+10 more)

### Community 30 - "DBA Assay Model"
Cohesion: 0.06
Nodes (38): _replicate_additions(), addition_signal_loading(), _basis(), _factors(), inflation(), joint_inflation(), _linearised(), replicate_scatter_ssr() (+30 more)

### Community 31 - "Dye-Alone Calibration Assay"
Cohesion: 0.04
Nodes (32): PlotAppearance, plot_appearance_default(), reset_plot_appearance_default(), set_plot_appearance_default(), _stored_plot_appearance(), _write_results_json(), export_results(), import_appearance() (+24 more)

### Community 32 - "Error Model Entry Form"
Cohesion: 0.05
Nodes (40): FitDiagnostics, InputShift, MisfitTest, Verdict, verdict(), test_a_conflict_lists_as_its_correction_only_the_inputs_it_judged(), test_moved_inputs_give_input_aware_beside_inputs_as_entered_with_one_power_of_ten(), test_moved_inputs_the_test_did_not_reject_quote_the_test_not_a_bound() (+32 more)

### Community 33 - "Base Assay Class"
Cohesion: 0.04
Nodes (11): _open_window(), _overlay_data(), _action(), FittingMainWindow, released(), _Sidebar, _StatusBar, UpdateCheckWorker (+3 more)

### Community 34 - "User-Facing Labels"
Cohesion: 0.04
Nodes (9): Field, FileCard, NavItem, OutlineButton, ProgressLine, ReadoutCard, SectionHeader, SessionSwitcher (+1 more)

### Community 35 - "Validation Coverage Checks"
Cohesion: 0.05
Nodes (31): test_a_change_in_how_a_row_is_generated_or_scored_retires_the_rows(), test_a_field_named_as_ignored_does_not_decide_the_exit_status(), test_a_field_one_run_writes_and_the_other_does_not_is_a_difference(), test_a_field_that_moved_is_named_with_its_case_and_seed(), test_a_half_written_line_costs_its_own_row_and_no_other(), test_a_key_only_one_run_holds_is_not_compared(), test_a_quantity_neither_run_could_produce_is_not_a_difference(), test_a_resumed_run_computes_only_the_missing_rows() (+23 more)

### Community 36 - "Fit Diagnostics Serialization"
Cohesion: 0.06
Nodes (11): MeasurementReader, ResultWriter, save_results(), get_reader(), get_writer(), register_reader(), register_writer(), isolated_registry() (+3 more)

### Community 37 - "Ensemble Statistics and Metrics"
Cohesion: 0.04
Nodes (16): _in_file(), write_measurements_csv(), write_measurements_txt(), load_measurements(), _write_raw_csv(), _write_raw_txt(), TestDispatch, TestBMGRoundTripAfterConcentrationFix (+8 more)

### Community 38 - "Validation Store Tests"
Cohesion: 0.05
Nodes (22): DBAAssay, fit_assay(), _assay(), _binary_free_host(), _competitive_free_host(), balance(), _decades_off(), _dye_signal() (+14 more)

### Community 39 - "Path Problem Geometry"
Cohesion: 0.05
Nodes (36): AssayType, _magnitude(), state_binding(), _tab_order(), test_a_condition_that_cannot_be_read_shows_no_number_under_input_uncertainty(), test_a_dye_alone_file_sets_the_signal_bounds_to_what_it_measured(), test_a_dye_alone_file_the_data_checks_refuse_is_named_with_the_refusal_itself(), test_a_stock_typed_in_its_field_reaches_the_fit_in_the_unit_shown() (+28 more)

### Community 40 - "Confidence Verdict Rejections"
Cohesion: 0.05
Nodes (28): Dataset, _format_of(), _from_file(), _make_ms(), _slice_channel(), SourceFile, _unit_token(), _unreadable() (+20 more)

### Community 41 - "Dark Mode Appearance"
Cohesion: 0.06
Nodes (8): Knob, _three_figures(), unit_text(), _caption(), _column(), _KnobRow, SimulationView, _widget()

### Community 42 - "Dataset Loading"
Cohesion: 0.08
Nodes (36): test_export_several_offers_no_folder_of_the_bundled_examples(), test_no_save_after_the_demo_offers_a_folder_inside_the_app(), test_the_outlier_removal_the_demo_applied_shows_in_measurement_settings(), test_no_tick_label_of_the_empty_titration_is_cut_at_an_edge(), test_every_link_to_the_help_raises_the_one_window_at_its_section(), _ancestors(), _assert_revealed(), _callout_action() (+28 more)

### Community 43 - "Shared and Addition Errors"
Cohesion: 0.06
Nodes (11): BarChip, _clear(), IndexChartView, IndexLegend, paint_index_bar(), paint_whisker(), SensitivityView, choose_source() (+3 more)

### Community 44 - "1:2 Host-Guest Assay"
Cohesion: 0.05
Nodes (35): _laid_out_width(), _over_white(), _replicates_on_bound(), _show(), _shown_fits(), _shown_text(), test_a_hidden_fit_draws_the_data_without_its_curve(), test_a_long_name_breaks_only_between_the_characters_a_reader_sees() (+27 more)

### Community 45 - "Validation Data Generation"
Cohesion: 0.07
Nodes (12): Conflict, _escape(), fmt_shift(), verdict_sentence(), _diagnostics(), _f_test(), _runs(), _shift() (+4 more)

### Community 46 - "Main Window Sessions"
Cohesion: 0.04
Nodes (24): FittingSession, side(), _SidePanel, _View, make_session(), build(), qapp(), _broken() (+16 more)

### Community 47 - "Ka Grid Intervals"
Cohesion: 0.06
Nodes (31): _fitted_offsets(), _parameter_vector(), _reproduces(), verify_imported_result(), _gda_assay(), _gda_scores(), _released(), _score_on() (+23 more)

### Community 48 - "Measurement Set Tests"
Cohesion: 0.05
Nodes (26): coverage_rows(), jobs(), test_a_case_stops_only_once_every_check_reading_it_has_passed_as_well(), test_a_case_that_fails_at_the_first_stage_goes_on_to_the_next(), test_a_case_whose_rate_has_passed_stops_where_it_is(), test_a_job_that_dies_is_stored_as_an_error_under_its_own_key(), test_a_one_step_null_case_can_fail_alone_and_pass_only_in_its_pooled_row(), test_a_pool_that_never_finishes_a_row_ends_the_run_rather_than_looping() (+18 more)

### Community 49 - "Session Fit and Export Actions"
Cohesion: 0.06
Nodes (36): _shares(), addition_loading(), _require_rising(), _as_count(), _build_assay(), build_concentration_vector(), simulate_dataset(), test_every_drawn_point_is_the_lowest_solution_over_the_inputs() (+28 more)

### Community 50 - "Session Editing and Status"
Cohesion: 0.06
Nodes (7): Header, _clear(), ConfidenceView, gap(), gap(), ProfileFigure, RegionFigure

### Community 51 - "Confidence View"
Cohesion: 0.05
Nodes (31): nominal_value(), spec_fraction(), _reported_sources(), sobol_design(), sobol_jobs(), SobolJobs, _ishigami(), _ishigami_truth() (+23 more)

### Community 52 - "GUI Layout Tests"
Cohesion: 0.06
Nodes (33): _demo(), fits(), second(), test_the_reference_takes_its_best_fit_from_the_lower_of_two_basins(), _bounded_solve(), _rank(), test_the_reference_counts_in_n_minus_p_only_what_its_best_fit_fitted(), test_the_reference_counts_no_binding_constant_its_best_fit_left_on_a_bound_of_the_box() (+25 more)

### Community 53 - "Binding Conditions Entry"
Cohesion: 0.06
Nodes (33): _concentration_keys(), _form(), test_a_binding_constant_is_entered_in_inverse_molar(), test_a_bound_set_from_code_is_the_very_number_it_was_written_from(), test_a_condition_that_cannot_be_used_is_named_and_reaches_no_fit_as_a_number(), test_a_dye_alone_bound_is_used_as_shown_so_retyping_it_changes_nothing(), test_a_lower_bound_above_the_upper_one_is_refused(), test_a_signal_parameter_has_no_upper_limit_until_one_is_entered() (+25 more)

### Community 54 - "Binding Help and Tests"
Cohesion: 0.05
Nodes (26): _axes(), _colours(), _drawn_text(), _import(), _items(), _many(), _marks(), _painted() (+18 more)

### Community 55 - "Validation Scenario Grids"
Cohesion: 0.06
Nodes (31): _figures(), margins(), test_every_saved_figure_has_the_one_margin_round_its_head_and_plots(), _drawn_labels(), _figure_texts(), _hold(), _near(), _shown() (+23 more)

### Community 56 - "Session Display State"
Cohesion: 0.06
Nodes (9): _sample_dataframe(), _sample_measurement_set(), TestDataAccess, TestFingerprint, TestImmutability, TestReplicaManagement, TestSetConcentrations, TestToAssay (+1 more)

### Community 58 - "Validation Run Jobs"
Cohesion: 0.07
Nodes (13): ExportMultipleDialog, _row(), export_batch(), ExportableArtefact, _data(), test_export_prefix_is_reused_only_for_the_same_dataset(), dialog(), _raise() (+5 more)

### Community 59 - "Conflict Verdict Sentences"
Cohesion: 0.08
Nodes (6): summarize_parameters(), _interval(), _replica(), _sample_fit_result(), TestSummarizeParameters, _with_moved_inputs()

### Community 60 - "Sobol Sensitivity Indices"
Cohesion: 0.07
Nodes (22): rows(), test_a_check_reads_only_the_cases_it_names(), test_a_family_is_pooled_over_the_seeds_every_one_of_its_cases_reached(), test_a_family_one_of_whose_cases_has_no_rows_is_not_published_as_the_family_s_rate(), test_a_filter_prints_the_matching_cases_and_says_that_it_did(), test_a_filter_that_matches_nothing_reads_no_rows_at_all(), test_a_filtered_check_that_reads_its_parent_whole_says_so_rather_than_naming_no_cases(), test_a_gap_in_a_case_s_seeds_ends_the_prefix_the_family_is_pooled_over() (+14 more)

### Community 61 - "Interval Inflation Factor"
Cohesion: 0.07
Nodes (15): _list_cases(), _list_checks(), main(), _criterion_text(), Rate, _rate_table(), render(), _render_csv() (+7 more)

### Community 62 - "Binding Form Model"
Cohesion: 0.07
Nodes (20): _count_thresholds(), _ladder_by_paths(), test_a_case_that_is_exactly_nominal_is_failed_about_one_time_in_fifty(), test_a_coverage_rate_fails_only_when_the_draws_put_it_below_the_level(), test_a_coverage_rate_the_data_put_above_bradley_s_far_end_is_a_pass_called_conservative(), test_a_ladder_of_one_stage_is_one_look(), test_a_lower_limit_claim_is_the_same_rule_the_other_way_round(), test_a_test_at_the_5_per_cent_level_fails_only_when_it_rejects_too_often() (+12 more)

### Community 63 - "Session Model State"
Cohesion: 0.07
Nodes (12): _extract_metadata(), _find_bmg_sheet(), _find_header_row(), is_bmg_workbook(), parse_bmg_workbook(), XlsxReader, TestBMGDetection, TestBMGParse (+4 more)

### Community 64 - "Interval Chart Widget"
Cohesion: 0.07
Nodes (5): EnsightReader, _minimal_ensight(), _read_legacy_var_signal(), TestParsing, TestSniffing

### Community 65 - "Binding View"
Cohesion: 0.06
Nodes (26): FitCancelled, watchful_fit(), run(), watchful_sensitivity(), run(), window(), average_fit(), dialogs() (+18 more)

### Community 66 - "Sensitivity View Blocks"
Cohesion: 0.07
Nodes (5): Place, _InputRow, _SourceRow, UncertaintyView, test_every_control_locks_while_a_run_reads_the_statement()

### Community 67 - "Validation Scenario IDs"
Cohesion: 0.06
Nodes (16): _more_sessions(), _settings_at_end(), session(), session(), test_add_files_adds_replicates_to_the_session_on_screen(), test_loading_into_a_new_session_and_choosing_no_file_leaves_the_sessions_as_they_were(), test_the_number_shortcuts_reach_the_sessions_in_order(), test_the_side_panel_toggle_hides_the_side_panel_of_every_view() (+8 more)

### Community 68 - "Validation Statistics Ladder"
Cohesion: 0.07
Nodes (15): _note(), plot_appearance_note(), _row(), SettingsWindow, worker_label(), check_for_updates(), get_bool(), set_appearance_mode() (+7 more)

### Community 69 - "EnSight File Reader"
Cohesion: 0.05
Nodes (7): competitive_signal_point(), TestCompetitiveBoundaries, TestCompetitiveModels, TestExtremeInputs, TestLinearModel, TestModelVsIndependentEquilibrium, TestRootRobustness

### Community 70 - "Binding View Tests"
Cohesion: 0.08
Nodes (18): test_the_budget_row_estimates_the_quantities_it_labels(), test_the_budget_row_names_every_quantity_the_application_prints(), test_the_spread_left_without_a_source_is_read_off_the_first_order_index(), blocking_cases(), blocking_row(), budget_labels(), budget_row(), coverage_cases() (+10 more)

### Community 71 - "BMG Workbook Parser"
Cohesion: 0.08
Nodes (21): ConditionalFit, _additions_only_fit(), _aware_fit(), _profile(), _show(), _shown(), _split_fit(), test_a_closed_end_far_below_the_others_never_reads_zero() (+13 more)

### Community 72 - "Fit and Import Actions"
Cohesion: 0.11
Nodes (10): fit_measurement_set_per_replica(), clean_pr_result(), _config(), _ida_conditions(), _ida_ms(), noisy_pr_result(), _replaced(), TestPerReplicateRecovery (+2 more)

### Community 73 - "Jasco File Reader"
Cohesion: 0.07
Nodes (11): _common_fields(), _config_to_dict(), _record_data(), _replica_fit(), offsets_held_at_zero(), test_a_bound_with_no_limit_is_written_as_strict_json_and_read_back_as_no_limit(), test_a_signal_parameter_the_fit_ended_on_an_entered_bound_is_named_with_that_bound(), TestOffsetsHeldAtZero (+3 more)

### Community 74 - "Titration Simulation"
Cohesion: 0.09
Nodes (9): file_filter(), readable_extensions(), BindingView, _BoundRow, _caption(), _clear(), _ConditionRow, _grid() (+1 more)

### Community 75 - "Input Uncertainty Controls"
Cohesion: 0.07
Nodes (21): _block_order(), _count_on_bound(), sobol_indices_from_outputs(), sobol_indices_with_ci(), estimate_of(), quantities(), _check_against_loop(), _ishigami_outputs() (+13 more)

### Community 76 - "Saved Figure Tests"
Cohesion: 0.12
Nodes (21): _equal(), TitrationData, _data(), _range(), _shown(), test_a_double_click_resets_the_view(), test_a_pinch_zooms(), test_a_plain_wheel_over_the_plot_scrolls_the_page_that_holds_it() (+13 more)

### Community 77 - "Reader Registry Protocol"
Cohesion: 0.08
Nodes (7): DyeAloneAssay, bounds_from_dye_alone(), fit_linear_assay(), _dye_alone_assay(), TestChainedWorkflow, TestDyeAloneEndToEnd, TestDyeAloneFailFast

### Community 79 - "Plot Appearance Tests"
Cohesion: 0.08
Nodes (24): assert_card_fits(), move_pointer(), _show(), test_a_fit_with_no_binding_constant_says_there_is_nothing_to_profile(), test_a_fit_with_no_profile_and_no_data_asks_for_the_data_before_the_fit(), test_a_profile_that_failed_says_why_in_plain_words_beside_the_readings(), test_an_imported_result_with_no_data_says_its_numbers_were_not_checked(), test_both_readings_write_their_value_in_tabular_figures() (+16 more)

### Community 80 - "Dilution Recovery Fitting"
Cohesion: 0.08
Nodes (7): _extent(), heat_map(), HeatBar, HeatmapFigure, _sample_fill(), SampleHistogram, x_of()

### Community 81 - "Variable Projection Profiles"
Cohesion: 0.10
Nodes (4): JascoReader, _minimal_jasco(), TestParsing, TestSniffing

### Community 82 - "Graph CI Workflow"
Cohesion: 0.05
Nodes (4): test_a_condition_with_no_known_unit_is_refused(), test_a_diluted_file_read_and_written_again_is_the_same_record(), test_a_file_that_reports_no_shifts_for_a_fit_that_made_them_describes_other_data(), test_the_file_survives_being_read_and_written_again()

### Community 83 - "Session Lifecycle Tests"
Cohesion: 0.05
Nodes (36): concurrency, group, env, ANTHROPIC_API_KEY, ANTHROPIC_MODEL, GRAPHIFY_NO_BACKUP, PYTHONHASHSEED, default (+28 more)

### Community 84 - "Results Serialization Tests"
Cohesion: 0.06
Nodes (35): runs-on, steps, strategy, jobs, build, publish_release, os, name (+27 more)

### Community 85 - "Build and Release Workflow"
Cohesion: 0.07
Nodes (8): Overlay, Simulation, species_groups(), tag_text(), _legend_items(), SimulationPlots, power_of_ten(), qapp()

### Community 86 - "Confidence View Tests"
Cohesion: 0.07
Nodes (5): _diluted_data(), test_a_diluted_fit_with_a_shared_source_is_read_back_as_the_fit_it_was(), _wait_until(), _diluted_score(), test_the_conditions_of_a_diluted_file_rebuild_the_diluted_assay()

### Community 88 - "Session Export Actions"
Cohesion: 0.09
Nodes (13): _evaluate_batch(), _fit_perturbed(), _init_worker(), _run_job(), _thread_capped_children(), _worker_fit(), _evaluate(), test_a_batch_over_worker_processes_leaves_this_process_uncapped() (+5 more)

### Community 89 - "Addition Error Validation"
Cohesion: 0.10
Nodes (4): _as_float(), TxtReader, TxtWriter, TestTxtReader

### Community 90 - "Replica Signal Access"
Cohesion: 0.10
Nodes (5): describe(), describe_log10(), linear_regression(), TestDescribe, TestLinearRegression

### Community 91 - "Z-Score Replica Filter"
Cohesion: 0.09
Nodes (28): Binding model view, Fit results view, Help window, Input-aware, Input uncertainty view, Inputs as entered, Ka confidence view, Measurements view (+20 more)

### Community 92 - "Fit View Reproduction"
Cohesion: 0.10
Nodes (14): qapp(), test_every_painted_component_of_the_fitted_demo_gets_its_room_and_no_plot_header_is_cut(), _wait(), qapp(), test_every_menu_of_the_fitted_demo_fits_its_rows_and_its_window_and_marks_its_choice(), _wait(), open_sections(), settle() (+6 more)

### Community 93 - "CSV File Reader"
Cohesion: 0.11
Nodes (13): load_measurements_multi(), _jasco(), test_channel_file_rejected(), test_duplicate_stems_disambiguated(), test_empty_paths_raises(), test_heterogeneous_declared_units_converted_before_stack(), test_mismatched_grid_rejected(), test_mismatched_point_counts_rejected() (+5 more)

### Community 95 - "Per-Replicate Fit Tests"
Cohesion: 0.08
Nodes (13): help_off_screen(), _plain(), test_each_settings_side_panel_is_explained_in_its_section(), test_every_section_uses_one_heading_convention(), test_every_section_with_a_demo_plot_ends_on_its_demo_ida_example(), test_no_help_opens_as_a_modal_dialog_with_its_own_buttons(), test_the_binding_model_section_follows_the_model_chosen(), test_the_help_menu_raises_the_same_window_at_the_view_on_screen() (+5 more)

### Community 96 - "Imported Result Verification"
Cohesion: 0.11
Nodes (5): extract_concentrations_from_file(), read_raw_concentrations(), save_concentration_vector(), TestConcentrationRoundTrip, TestExtractConcentrations

### Community 97 - "Concentration Vector IO"
Cohesion: 0.11
Nodes (4): ZScoreReplicaFilter, _ms_few_replicas(), _ms_with_outlier(), TestZScoreReplicaFilter

### Community 98 - "Tab-Separated Reader Writer"
Cohesion: 0.12
Nodes (13): _open_menu(), _point_at(), render(), _settle(), _snapshot(), _wait(), test_a_pointer_with_no_plot_on_screen_is_refused(), test_a_render_at_a_scale_has_that_many_device_pixels_per_logical_pixel() (+5 more)

### Community 100 - "Main Window Views"
Cohesion: 0.13
Nodes (17): _data(), fitted(), _holding(), make_model(), build(), _state(), test_a_cancelled_fit_leaves_the_previous_result_as_it_was(), test_a_condition_hides_the_fit_once_its_edit_is_finished_and_setting_it_back_shows_it_again() (+9 more)

### Community 101 - "Results File Provenance Checks"
Cohesion: 0.13
Nodes (5): badge(), menu(), PlotAppearanceView, body(), _widget()

### Community 102 - "Session Model Consistency Tests"
Cohesion: 0.10
Nodes (7): SensitivityRunError, SensitivityWorker, test_worker_delivers_a_held_back_count_as_soon_as_a_cancel_is_seen(), run(), test_worker_reports_an_unexpected_failure_in_plain_words(), written(), test_worker_throttles_progress_but_never_drops_the_last_count()

### Community 103 - "Parameter Summary Reporting"
Cohesion: 0.14
Nodes (13): _accent_pixels(), check_window(), _name(), open_menu(), openers(), problems(), _host(), test_a_choice_menu_longer_than_its_window_is_capped_scrolls_to_every_row_and_opens_on_its_current_one() (+5 more)

### Community 104 - "Background Sensitivity Runner"
Cohesion: 0.10
Nodes (11): conditional_variance(), _exact_row(), test_a_row_whose_fits_stayed_inside_the_ka_box_is_the_one_the_quadrature_judges(), test_a_row_with_a_fit_on_a_ka_bound_says_nothing_about_the_source_variance(), test_a_small_shared_source_is_its_own_percent_in_decades(), test_reducing_a_shared_source_leaves_the_inputs_it_loads_alone(), test_the_closed_budget_of_a_test_function_is_the_one_sampling_it_finds(), test_the_variance_of_a_shared_source_is_the_integral_of_the_law_it_is_drawn_from() (+3 more)

### Community 105 - "Help Window Text"
Cohesion: 0.09
Nodes (12): _cut_interval(), _interval(), edge(), _read_steps(), halve(), _scan_turns(), scan(), test_a_gap_in_the_accepted_ka_values_is_reported_as_a_split_interval() (+4 more)

### Community 106 - "Measurement Identity Keys"
Cohesion: 0.11
Nodes (13): grid_label(), histogram(), Histogram, Marker, _reading_marker(), number(), _readings(), _row() (+5 more)

### Community 107 - "Concentration Data Validation"
Cohesion: 0.16
Nodes (10): check(), clashing_names(), cut_axis_text(), cut_headers(), cut_labels(), cut_sideways(), interactive(), _name() (+2 more)

### Community 108 - "Multi-File Replicate Loading"
Cohesion: 0.11
Nodes (6): concentration_problem(), at(), _molar_text(), _no_measurements(), _whose(), InvalidData

### Community 109 - "Fit Result Serialization"
Cohesion: 0.12
Nodes (4): diamond(), LegendRow, paint_symbol(), spaced_ticks()

### Community 111 - "Concentration Grid Editing"
Cohesion: 0.10
Nodes (6): unexpected(), ProfileWorker, _release(), test_a_worker_failure_names_the_step_and_the_log(), test_a_fit_the_pipeline_refuses_is_reported_in_its_own_words(), raising()

### Community 112 - "Slider Knob Scaling"
Cohesion: 0.13
Nodes (8): DesignStyle, _contrast(), fusion(), _luminance(), restore_mode(), test_a_message_box_icon_stands_out_from_the_box_in_either_mode(), test_a_message_box_reads_in_either_mode(), test_the_mode_chosen_is_the_scheme_qt_draws_in_against_the_operating_system()

### Community 114 - "GUI Render Test Helpers"
Cohesion: 0.21
Nodes (4): GDAAssay, TestGDAQuantityConditions, _gda(), TestGDAFailFast

### Community 115 - "Value and Interval Formatting"
Cohesion: 0.13
Nodes (4): get_step(), PreprocessingStep, register_step(), TestRegistry

### Community 116 - "Simulation View"
Cohesion: 0.15
Nodes (5): ida_signal(), _bounds_with_i0_window(), TestIDARecoveryNonzeroI0, TestFitViewAtMovedInputs, signal()

### Community 117 - "Simulation Plots and Overlay"
Cohesion: 0.12
Nodes (11): perturbable_inputs(), test_one_run_is_quoted_the_same_number_of_fits_wherever_it_is_counted(), run(), test_the_titrant_stock_is_not_an_input_of_its_own(), test_inputs_are_ordered_with_the_titrant_last(), _bound_facts(), exact_row(), work() (+3 more)

### Community 118 - "Sensitivity Worker Processes"
Cohesion: 0.14
Nodes (5): drop(), commit(), SliderEnd, commit(), SliderEndOutline

### Community 120 - "Fit Cancellation Test Stubs"
Cohesion: 0.12
Nodes (13): top(), residual(), test_a_gap_inside_one_search_cell_is_reported_as_the_fixed_input_interval_reports_it(), test_an_accepted_stretch_past_a_step_of_the_cut_off_is_inside_the_input_aware_interval_too(), _vanishing(), _grid_projection(), _independent_one_ka(), solve() (+5 more)

### Community 121 - "Sensitivity Export Fixtures"
Cohesion: 0.16
Nodes (10): _button(), _offered_folders(), _on_screen(), test_a_save_offers_the_folder_of_the_data_it_was_made_from(), test_every_empty_view_offers_load_data_and_the_demo_and_draws_no_bare_axes(), test_no_view_says_there_is_no_fit_while_the_fit_runs(), test_the_demo_action_loads_and_fits_in_the_same_session(), test_the_load_action_loads_into_the_same_session() (+2 more)

### Community 122 - "Session Model Rule Tests"
Cohesion: 0.22
Nodes (13): simulate_species(), X(), _free_fixed_exactly(), _sig(), _sp(), test_dba_species_close_mass_balance_and_rebuild_signal(), test_dba_species_hold_their_digits_where_the_fixed_species_is_all_but_used_up(), test_dye_alone_species_is_the_titrant() (+5 more)

### Community 123 - "Uncertainty Budget Validation"
Cohesion: 0.14
Nodes (7): _again_on_display(), main(), _pointer(), render_all(), render_screen(), set_int(), test_the_command_renders_every_reference_screen_in_both_themes()

### Community 125 - "Update Check and Download"
Cohesion: 0.20
Nodes (4): prepare_plot_data(), _simple_ms(), TestPrepPlotDataFits, TestPrepPlotDataReplicas

### Community 126 - "Download Worker Dialog"
Cohesion: 0.17
Nodes (9): SensitivityResult, _design_fits(), on_bound_note(), _pct(), _reduced_text(), _source_spec(), stated_pct(), stated_text() (+1 more)

### Community 130 - "Validation Check Rows"
Cohesion: 0.18
Nodes (11): _cue(), _fitted(), _same(), session(), test_fit_results_and_plot_appearance_draw_one_plot_whatever_the_replicate_display(), test_measurements_draws_the_same_points_raw_with_no_curve(), test_measurements_names_the_fitted_value_and_opens_fit_results(), test_the_cue_is_gone_while_a_fit_runs() (+3 more)

### Community 131 - "Reference F-Test Profiles"
Cohesion: 0.14
Nodes (9): is_shared(), source_name(), _assay(), source_label(), source_plots(), SourcePlot, _sweep(), what_if_answer() (+1 more)

### Community 132 - "Dropdown Widget"
Cohesion: 0.13
Nodes (17): Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save), Pint units audit, au = [signal] dimension fix, core/units.py (reference), core/pipeline/fit_pipeline.py (reference), core/optimizer/scaling.py _scale_factor (reference), test_registry_units.py (reference), Pint practical reference (+9 more)

### Community 134 - "Titration Data and Plot Axes"
Cohesion: 0.12
Nodes (9): callouts(), _dropped_groups(), _duration(), _fitted_samples(), _no_index_reason(), seed_stat(), Stat, stopped_sentence() (+1 more)

### Community 135 - "Dilution Conditions"
Cohesion: 0.12
Nodes (8): index_chart(), IndexChart, IndexRow, ka_blocks(), ordered_sources(), what_if_sources(), withheld_note(), withheld_title()

### Community 136 - "Session Data Edits and Clearing"
Cohesion: 0.15
Nodes (7): delta_e2000(), _lab(), over(), test_both_themes_define_the_same_tokens_as_hex_colours(), test_delta_e2000_reference_values(), test_each_replicate_colour_reads_on_the_plot_and_apart_from_every_other_mark(), test_the_reference_screens_are_the_ones_the_design_names_and_the_render_command_draws()

### Community 138 - "Main Window Tests"
Cohesion: 0.13
Nodes (5): _nearer_bound(), _rest_coefficients(), _rest_on_bounds(), test_a_constant_rests_on_its_bound_only_where_the_objective_there_is_no_higher_than_where_the_search_stopped(), rest()

### Community 140 - "Fit Worker Cleanup Tests"
Cohesion: 0.16
Nodes (9): contrast(), test_a_disabled_slider_and_toggle_take_no_accent(), test_coloured_text_meets_aa_on_its_tint(), test_contrast_reference_values(), test_disabled_text_is_quiet_yet_readable_on_every_ground_a_disabled_control_stands_on(), test_every_palette_role_of_every_group_is_a_token_of_the_theme(), test_text_meets_aa_on_every_background(), test_the_series_colours_stand_out_from_the_plot_surface() (+1 more)

### Community 141 - "Plain Text Labels"
Cohesion: 0.13
Nodes (15): DBA host-to-dye titration data, Dye-alone calibration data, GDA titration data, IDA titration data, Data meta data readme, Dye-alone linear fit results, SupraSimFit design system, One meaning per colour principle (+7 more)

### Community 143 - "Budget Validation Cases"
Cohesion: 0.16
Nodes (9): budget_table(), BudgetTable, Cell, _decimals_apart(), _figures(), _minus(), _number(), share() (+1 more)

### Community 145 - "Datasets and Design System"
Cohesion: 0.18
Nodes (4): is_newer(), newest_release(), test_a_beta_build_is_offered_the_newest_published_release_beta_or_stable(), TestIsNewer

### Community 146 - "Parameter Kinds and Binding Constants"
Cohesion: 0.18
Nodes (7): _fitted(), saved(), session(), _svg_text(), test_a_saved_fit_carries_the_legend_the_curve_and_the_summary(), test_measurements_saves_the_raw_titration_with_its_legend_and_no_fit(), _write()

### Community 148 - "Files Table Widget"
Cohesion: 0.25
Nodes (4): _noisy_ms(), _per_replicate_record(), _simple_fit_result(), TestMeanFollowsTheFittedReplicates

### Community 150 - "Documentation Currency Tests"
Cohesion: 0.16
Nodes (7): heatmaps(), ka_axis(), _ka_ticks(), _linear_ticks(), _offset_axis(), _unit_after(), _usable()

### Community 153 - "Slider Widget"
Cohesion: 0.14
Nodes (8): run(), made_on(), _deliver_sensitivity(), test_a_bound_that_cannot_be_read_hides_the_fit(), test_a_sensitivity_run_is_hidden_and_shown_on_its_own_record(), test_a_sensitivity_run_is_hidden_by_a_bound_or_the_replicate_mode_its_baseline_was_not_fitted_under(), test_changing_an_uncertainty_hides_the_sensitivity_run_it_was_drawn_from(), _type_bound()

### Community 154 - "Titration Plot Widget"
Cohesion: 0.14
Nodes (6): _live_texts(), test_no_live_text_names_machinery_the_app_does_not_have(), test_the_architecture_table_names_every_pipeline_module(), test_the_documents_name_the_fit_the_app_performs(), test_the_scan_reaches_the_texts_a_reader_and_the_program_depend_on(), test_the_validation_readme_lists_every_check_with_its_claim_and_criterion()

### Community 155 - "Lack-of-Fit Parameter Tests"
Cohesion: 0.14
Nodes (6): test_the_binding_model_help_points_at_the_view_the_uncertainties_are_entered_in(), test_the_instructions_list_every_module_of_the_fitting_pipeline(), test_the_readme_explains_every_basis_a_noise_law_can_report(), test_the_readme_explains_every_verdict_a_fit_can_report(), test_the_validation_readme_names_every_check_the_package_runs(), test_the_validation_readme_quotes_each_check_s_own_claim()

### Community 159 - "Fit Config Serialization"
Cohesion: 0.18
Nodes (3): _os_label(), _pick_asset(), UpdateAvailableDialog

### Community 160 - "Result Mismatch Notes"
Cohesion: 0.19
Nodes (6): _holding(), _inconsistencies(), _signals(), test_an_edit_is_said_once(), test_every_notification_finds_the_model_consistent(), test_no_view_raises_and_each_draws_once()

### Community 162 - "Render Harness Tests"
Cohesion: 0.18
Nodes (4): icon(), pixmap(), svg(), test_every_icon_is_valid_svg()

### Community 164 - "Stepwise Mass Balance Tests"
Cohesion: 0.18
Nodes (3): fmt_interval_html(), _interval_text(), TestFmtInterval

### Community 165 - "Simulated Truth Conditions"
Cohesion: 0.17
Nodes (5): badge(), config_summary(), figure_caption(), figure_notes(), KaBlock

### Community 168 - "Test Store Fixtures"
Cohesion: 0.29
Nodes (6): _settle(), test_a_check_that_reported_is_deleted_only_once_its_thread_has_ended(), test_a_finished_check_lets_go_of_itself_and_not_of_the_check_that_replaced_it(), test_asking_for_a_check_while_one_is_running_says_so(), test_quitting_does_not_wait_on_the_check_without_a_limit(), _window()

### Community 169 - "Replicate Statistics Round Trip"
Cohesion: 0.21
Nodes (4): _gda_assay(), TestCancellation, should_cancel(), TestResolveBounds

### Community 170 - "Interval Widening Reasons"
Cohesion: 0.18
Nodes (3): test_before_any_fit_the_view_says_what_to_do_with_the_platform_s_shortcut(), test_before_any_fit_the_view_says_what_to_do_with_the_platform_s_shortcut(), test_before_any_run_the_view_says_what_to_do_with_the_platform_s_shortcut()

### Community 171 - "Parameter Bound Entry"
Cohesion: 0.20
Nodes (4): qapp(), test_the_fitted_state_is_drawn_after_the_fit_and_its_profile(), noting_snapshot(), test_the_heatmap_state_reads_the_cell_under_the_pointer()

### Community 172 - "Sidebar and Status Bar"
Cohesion: 0.25
Nodes (3): _Accepter, _Fallback, _Rejecter

### Community 173 - "Bound Estimate Formatting"
Cohesion: 0.25
Nodes (4): _round_trip(), test_dropped_replicates_are_exported_too(), test_seventeen_digit_values_survive_export_and_reload(), test_shipped_datasets_keep_their_fingerprint_through_an_export()

### Community 175 - "Side Panel Label Width"
Cohesion: 0.20
Nodes (5): build_artefacts(), _write_results_csv(), _write_results_txt(), test_export_results_and_the_batch_json_record_the_session_s_appearance(), test_save_plot_follows_the_ka_confidence_plot_not_the_held_fit()

### Community 177 - "Plot Export Components"
Cohesion: 0.20
Nodes (5): facts(), test_a_closed_interval_that_misses_the_truth_is_counted_over_every_fit(), test_a_closed_lower_edge_of_the_second_constant_above_the_truth_is_counted_whatever_the_upper_side_does(), test_the_coverage_of_a_weighted_fit_is_split_by_how_far_its_weights_spread(), test_the_one_step_null_judges_a_second_constant_closed_below()

### Community 178 - "Stepwise Assay Registration"
Cohesion: 0.28
Nodes (3): axis_text_problems(), _tick_band(), title_rect()

### Community 181 - "Project Docs and References"
Cohesion: 0.28
Nodes (3): _canonical_unit(), fmt_unit_html(), TestFmtUnitHtml

### Community 183 - "Replicate Fit Quality Scores"
Cohesion: 0.25
Nodes (6): budget_csv_rows(), row(), budget_refusal(), _csv_interval(), _csv_number(), _write_budget_csv()

### Community 187 - "Data Fingerprint and Refusals"
Cohesion: 0.29
Nodes (3): _at_bound(), _ka_boxes(), _replicate_values()

### Community 188 - "Profile Interval Literature"
Cohesion: 0.25
Nodes (5): figure_head(), PlotHeader, PlotNavigation, Plots (Design §7), Saved figure

### Community 191 - "On-Bound Estimate Display"
Cohesion: 0.29
Nodes (4): _close(), _controls(), _ink(), test_every_disabled_control_draws_its_text_and_icon_in_text_disabled()

### Community 192 - "R² Formatting"
Cohesion: 0.25
Nodes (4): make_model(), build(), store(), results()

### Community 197 - "Stepwise Reference Solve"
Cohesion: 0.29
Nodes (7): SupraSimFit Readme, data/Readme.md (reference), docs/scientific-summary.md (reference), Sinn et al. 2019 CB8 indicator-displacement assay, Sinn et al. 2020 guest-displacement assay, SupraSimFit desktop app, validation/README.md (reference)

### Community 198 - "Dialog Recording Fixtures"
Cohesion: 0.29
Nodes (4): status_messages(), test_a_finished_fit_names_the_replicates_it_left_out_and_why(), test_an_edit_in_place_says_what_it_did_and_not_that_data_were_loaded(), test_the_status_bar_stops_describing_results_that_have_been_hidden()

### Community 203 - "Binding Constant Profiles"
Cohesion: 0.33
Nodes (3): _cancelled(), _evaluate(), _tally()

### Community 204 - "Sobol Sensitivity Analysis"
Cohesion: 0.33
Nodes (6): Bates & Watts 1988, F-test profile interval, Hodges & Sargent 2001, Input-aware penalised profile interval, Raue et al. 2009, Signal coefficient degeneracy

### Community 205 - "Simulated Data Export"
Cohesion: 0.40
Nodes (4): _axis_value(), Heatmap, heatmap_readout(), _signed_pct()

### Community 208 - "Simulation Measurement Set"
Cohesion: 0.33
Nodes (4): fit(), _power_law(), fit(), fit()

### Community 210 - "Assay Category Metadata"
Cohesion: 0.33
Nodes (3): facts(), test_a_weighted_fit_reports_the_law_it_was_weighted_by(), test_the_reported_interval_is_judged_and_its_cost_reported_beside_it()

### Community 211 - "Input Error Quantiles"
Cohesion: 0.33
Nodes (3): _decades_apart(), test_a_coefficient_the_minimum_holds_on_its_bound_is_not_counted_in_either_computation(), test_a_constant_whose_objective_falls_to_its_bound_rests_on_it_in_both_computations()

### Community 217 - "Plot Labels and Export"
Cohesion: 0.40
Nodes (3): literals(), test_no_module_of_the_interface_carries_a_literal(), test_the_literal_guard_catches_each_kind_of_offender()

### Community 221 - "Titrant Perturbation Check"
Cohesion: 0.40
Nodes (5): Validation README, fit_measurement_set, Seed ladder 100→200→400, validation.criteria.ladder_operating_characteristic, Result store (code-hashed jsonl)

### Community 223 - "Combined Test Findings"
Cohesion: 0.50
Nodes (4): Dilution of fixed totals, Scaling identity of elasticities, Sobol' 2001, Sobol' variance decomposition

### Community 225 - "Profile Reading Drawing"
Cohesion: 0.67
Nodes (3): _unguarded_share(), objective(), scatter()

### Community 226 - "Profile Curve Height"
Cohesion: 0.67
Nodes (3): Input conflict statistic, Lack-of-fit F test and runs test, Holm-combined verdict

### Community 227 - "Profile Cut-off Threshold"
Cohesion: 0.67
Nodes (3): Hadi & Simonoff 1993, Replicate forward search and Cochran test, Replicates averaged, not pooled

## Ambiguous Edges - Review These
- `Variable projection fit` → `Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save)`  [AMBIGUOUS]
  docs/fitting_workflow.jpg · relation: conceptually_related_to

## Knowledge Gaps
- **55 isolated node(s):** `uv`, `fitting-app`, `Bradley, Robustness? (1978)`, `Buehler, Some validity criteria for statistical inferences (1959)`, `core/units.py (reference)` (+50 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3931 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **103 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AssayType` connect `Path Problem Geometry` to `Error Model Sources`, `Assay Module Definitions`, `Reference Screen Rendering`, `Reference F-Test Profiles`, `Theme and Figure Painting`, `Linearised Projected Fits`, `Input-Aware Fitting`, `Fit Diagnostics Statistics`, `Export Multiple Dialog`, `Validation Check Rows`, `Results CSV Export`, `Sensitivity Result Formatting`, `Units and Fit Pipeline Design`, `IDA Assay Fitting Pipeline`, `Menu and Popover Painting`, `Variance Budget Computation`, `Hidden Fits Tests`, `Joint Confidence Region`, `Parameter Kinds and Binding Constants`, `Painted Text and Axes`, `Noise Law Model`, `Profile Likelihood Fitting`, `Input-Aware Documentation Tests`, `Budget and Analysis Form`, `Validation Table Tests`, `Data Preprocessing Pipeline`, `Lack-of-Fit Parameter Tests`, `Word-Breaking Label`, `DBA Assay Model`, `Validation Store Tests`, `Dataset Loading`, `1:2 Host-Guest Assay`, `Main Window Sessions`, `Binding Conditions Entry`, `Binding Help and Tests`, `Validation Scenario Grids`, `Data Load Integrity Tests`, `Reference Interval Validation`, `Data Fingerprint and Refusals`, `Conflict Verdict Sentences`, `Validation Scenario IDs`, `BMG Workbook Parser`, `Jasco File Reader`, `Reader Registry Protocol`, `Plot Zoom Navigation`, `Per-Replicate Fit Tests`, `Main Window Views`, `Results File Provenance Checks`, `Measurement Identity Keys`, `GUI Render Test Helpers`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 33 inferred relationships involving `ErrorModel` (e.g. with `FitConfig` and `reports_conditional()`) actually correct?**
  _`ErrorModel` has 33 INFERRED edges - model-reasoned connections that need verification._
- **What connects `uv`, `fitting-app`, `Bradley, Robustness? (1978)` to the rest of the system?**
  _55 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Error Model Sources` be split into smaller, more focused modules?**
  _Cohesion score 0.014537264537264538 - nodes in this community are weakly interconnected._
- **Why does `SessionModel` connect `Fit Diagnostics Statistics` to `Error Model Sources`, `Reference Screen Rendering`, `Theme and Figure Painting`, `Linearised Projected Fits`, `Input-Aware Fitting`, `Export Multiple Dialog`, `Joint Confidence Region`, `Simulation Settings`, `Input-Aware Documentation Tests`, `Dye-Alone Calibration Assay`, `Path Problem Geometry`, `Confidence Verdict Rejections`, `Dark Mode Appearance`, `Shared and Addition Errors`, `Main Window Sessions`, `Session Editing and Status`, `Reference Interval Validation`, `R² Formatting`, `Sensitivity View Blocks`, `BMG Workbook Parser`, `Titration Simulation`, `Measurements View`, `Build and Release Workflow`, `Plot Zoom Navigation`, `Main Window Views`, `Results File Provenance Checks`, `Session Model Consistency Tests`, `Concentration Grid Editing`, `Sensitivity Export Fixtures`, `Download Worker Dialog`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 73 inferred relationships involving `MeasurementSet` (e.g. with `BaseAssay` and `prepare_plot_data()`) actually correct?**
  _`MeasurementSet` has 73 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Variable projection fit` and `Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._