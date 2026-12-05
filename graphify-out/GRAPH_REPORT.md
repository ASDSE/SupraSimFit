# Graph Report - SupraSimFit  (2026-12-03)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 9507 nodes · 26007 edges · 239 communities (170 shown, 69 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 2243 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `52988042`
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
- Replicate Outlier Detection
- Update Check and Download
- Download Worker Dialog
- Session Copy and Cancellation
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
- Profile Interval Literature
- Status Dot Widget
- Session Test Fixtures
- R² Formatting
- Titration Legend Redraw
- Replicate Spread Columns
- Stepwise Reference Solve
- Dialog Recording Fixtures
- Stepwise Release Precision
- Solver Speciation Robustness Tests
- Validation Code Hashing
- Validation Seed Ladder
- Binding Constant Profiles
- Sobol Sensitivity Analysis
- Simulated Data Export
- Simulation Measurement Set
- Parameter Name Formatting
- Profile Curve Rendering
- App Theme Source
- Error Budget Spread

## God Nodes (most connected - your core abstractions)
1. `AssayType` - 288 edges
2. `ErrorModel` - 228 edges
3. `MeasurementSet` - 225 edges
4. `FitConfig` - 207 edges
5. `InputSpec` - 201 edges
6. `Theme` - 193 edges
7. `Projection` - 192 edges
8. `FitResult` - 189 edges
9. `SessionModel` - 182 edges
10. `space()` - 148 edges

## Surprising Connections (you probably didn't know these)
- `test_a_duplicate_session_takes_the_appearance_of_the_one_it_copies()` --uses--> `Change`  [INFERRED]
  tests/unit/gui/test_plot_appearance.py → gui/session_model.py
- `test_setting_an_appearance_says_so_once_and_setting_it_again_says_nothing()` --uses--> `Change`  [INFERRED]
  tests/unit/gui/test_plot_appearance.py → gui/session_model.py
- `curve()` --calls--> `Curve`  [INFERRED]
  tests/unit/gui/test_results.py → gui/confidence.py
- `test_the_settings_show_what_the_mode_needs_and_lock_during_a_run()` --uses--> `SensitivityMode`  [INFERRED]
  tests/unit/gui/test_sensitivity_view.py → core/pipeline/sensitivity.py
- `scores_off_by()` --indirect_call--> `released()`  [INFERRED]
  tests/unit/test_released_results.py → gui/main_window.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Saved figure export pipeline** — docs_design_design_saved_figure, docs_design_design_export_stacked, docs_design_design_export_widget, docs_design_design_figure_head [EXTRACTED 0.90]
- **Model checking verdict combining misfit and conflict tests** — docs_scientific_summary_lack_of_fit_test, docs_scientific_summary_conflict_statistic, docs_scientific_summary_verdict [EXTRACTED 0.90]
- **Validation rate judging framework** — validation_readme_bradley_criterion, validation_readme_seed_ladder, validation_readme_closed_coverage, validation_readme_result_store [INFERRED 0.75]
- **Ka uncertainty interval constructions** — docs_scientific_summary_profile, docs_scientific_summary_f_test_interval, docs_scientific_summary_design_effect, docs_scientific_summary_input_aware_interval, docs_scientific_summary_joint_region [INFERRED 0.80]
- **Example assay datasets** — data_dba_system_host_to_dye, data_gda_system, data_ida_system, data_dye_alone [INFERRED 0.80]

## Communities (239 total, 69 thin omitted)

### Community 0 - "Error Model Sources"
Cohesion: 0.02
Nodes (113): describe(), describe_log10(), rejections(), FitResult, _at_bound(), _binding_constant_keys(), fit_replica_ids(), input_replica_ids() (+105 more)

### Community 1 - "Assay Module Definitions"
Cohesion: 0.02
Nodes (78): _all_valid(), _competitive_free_host(), competitive_signal_point(), _competitive_speciation(), _competitive_species_grid(), competitive_species_point(), dba_signal(), dba_species() (+70 more)

### Community 2 - "Reference Screen Rendering"
Cohesion: 0.02
Nodes (61): DyeAloneAssay, bounds_from_dye_alone(), fit_assay(), fit_linear_assay(), fit_measurement_set(), FitConfig, _record_data(), _replica_fit() (+53 more)

### Community 3 - "Fit Diagnostics Statistics"
Cohesion: 0.03
Nodes (35): BaseAssay, create_dba_host_to_dye(), AssayMetadata, get_metadata(), list_assay_types(), _excluded_reason(), _resolve_bounds(), _titrant_stock() (+27 more)

### Community 4 - "Theme and Figure Painting"
Cohesion: 0.03
Nodes (85): estimated_fit_count(), estimated_model_solves(), SensitivityConfig, SensitivityMode, _grid(), test_the_cost_of_a_sample_size_is_the_fit_count_of_the_run(), test_a_heatmap_axis_problem_names_the_span_beside_the_settings(), _assert_identical() (+77 more)

### Community 5 - "Linearised Projected Fits"
Cohesion: 0.03
Nodes (85): is_shared(), SensitivityResult, fmt_param(), fmt_param_plain(), superscript(), tick_label(), _assay(), _axis_value() (+77 more)

### Community 6 - "Input-Aware Fitting"
Cohesion: 0.02
Nodes (79): _nearer_bound(), _as_count(), _build_assay(), build_concentration_vector(), simulate_dataset(), simulate_signal(), simulate_species(), two_part_sd() (+71 more)

### Community 7 - "IDA Assay Fitting Pipeline"
Cohesion: 0.02
Nodes (63): calculate_fit_metrics(), linear_regression(), fit_view(), _fitted_offsets(), _parameter_vector(), _record_assay(), _reproduces(), verify_imported_result() (+55 more)

### Community 8 - "Export Multiple Dialog"
Cohesion: 0.03
Nodes (67): budget_of(), _density_ratio(), elasticities(), elasticity_perturbations(), homogeneity_sum(), homogeneity_tolerance(), identity_applies(), what_if() (+59 more)

### Community 9 - "Input Uncertainty Specs"
Cohesion: 0.03
Nodes (38): _linearised(), _fixed_inputs(), cut(), reported(), result(), _fit_perturbed(), FittedParameters, _ka_text() (+30 more)

### Community 10 - "Results CSV Export"
Cohesion: 0.04
Nodes (94): AssayType, _cochran_limit(), q(), replicate_outliers(), _make_gda_data(), _single_ka_setup(), _assay(), _compensated_bounds() (+86 more)

### Community 11 - "Sensitivity Result Formatting"
Cohesion: 0.03
Nodes (83): at_edge(), AwareFit, AwareProfile, AwareResult, conflict(), _edges(), _excess(), fit_jacobian() (+75 more)

### Community 12 - "Button and Checkbox Widgets"
Cohesion: 0.03
Nodes (84): KaInterval, _bump_profile(), _conflicted(), _crossings(), _pixel(), test_a_constant_its_bounds_fix_has_no_profile_plot(), test_a_drop_close_to_minus_100_percent_is_not_rounded_to_it(), test_a_fit_of_exact_inputs_has_the_one_reading_as_entered() (+76 more)

### Community 13 - "Hidden Fits Tests"
Cohesion: 0.03
Nodes (22): ConditionalFit, _config_to_dict(), _finite_or_none(), parameters_on_bound(), test_the_status_bar_says_a_constant_on_an_end_of_its_search_box_is_not_limited_there(), _interval(), _replica(), _sample_fit_result() (+14 more)

### Community 14 - "Menu and Popover Painting"
Cohesion: 0.03
Nodes (53): _flatness(), noise_law(), NoiseBasis, NoiseLaw, _read_share(), objective(), replicate_scatter(), _scatter() (+45 more)

### Community 15 - "Variance Budget Computation"
Cohesion: 0.03
Nodes (19): decimal_text(), field_text(), parse_decimal(), parse_number(), times_ten(), AdditionsEntry, _count(), InputEntry (+11 more)

### Community 16 - "Fit Result Container"
Cohesion: 0.04
Nodes (30): _add_grid_line(), apply_plot_theme(), axis_box(), fit_line(), _follow_ticks_with_grid(), update(), least_height(), px() (+22 more)

### Community 17 - "Joint Confidence Region"
Cohesion: 0.04
Nodes (18): fmt_species(), Grid, _knobs(), Noise, Overlay, _ParamDefault, SimulationForm, SimulationProblem (+10 more)

### Community 18 - "Ka Profile Intervals"
Cohesion: 0.03
Nodes (57): addition_noise_covariance(), AdditionDraws, _bootstrap_ratios(), conflict_added(), conflict_p_value(), conflict_reference(), conflict_test(), _count_runs() (+49 more)

### Community 19 - "Painted Text and Axes"
Cohesion: 0.04
Nodes (50): AdditionError, ErrorModel, shared_key(), SharedSource, source_problems(), specs_to_dict(), validate(), default_worker_count() (+42 more)

### Community 20 - "Noise Law Model"
Cohesion: 0.03
Nodes (13): Amount, binding_constants(), BindingForm, _bound_text(), BoundEntry, ConditionEntry, dye_alone_keys(), _entry() (+5 more)

### Community 21 - "Simulation Settings"
Cohesion: 0.04
Nodes (53): InputSpec, SpecKind, specs_from_dict(), restate(), TestStatedUncertainty, demo_session(), test_a_waiting_conversion_is_made_against_the_condition_once_its_edit_is_finished(), _assert_spec() (+45 more)

### Community 22 - "Profile Likelihood Fitting"
Cohesion: 0.04
Nodes (31): badge(), Callout, canvas_section(), _card_rule(), copyable(), ElidedLabel, EmptyState, _fill() (+23 more)

### Community 23 - "Measurement Set Container"
Cohesion: 0.04
Nodes (17): diamond(), _focus_ring(), _menu_command(), _menu_separator(), MenuRow, paint_popover(), paint_raised(), paint_rich() (+9 more)

### Community 24 - "Card and Label Widgets"
Cohesion: 0.03
Nodes (16): MeasurementSet, apply_preprocessing(), get_step(), PreprocessingStep, register_step(), ZScoreReplicaFilter, _perturbed_ms(), ProfileWorker (+8 more)

### Community 25 - "Budget and Analysis Form"
Cohesion: 0.04
Nodes (60): HG2Assay, addition_loading(), perturb_titrant(), _require_rising(), test_the_readout_reads_the_profile_between_the_drawn_points(), test_a_source_common_to_every_concentration_widens_the_interval_by_its_own_sigma(), edge(), penalised() (+52 more)

### Community 26 - "Validation Table Tests"
Cohesion: 0.04
Nodes (50): fake_run(), state_dilution(), _deliver_sensitivity(), _load(), _session(), _settle(), _start(), _state_an_uncertainty() (+42 more)

### Community 27 - "Data Preprocessing Pipeline"
Cohesion: 0.04
Nodes (12): ConcentrationGrid, Field, FileCard, IntervalChart, LegendRow, OutlineButton, spaced_ticks(), font() (+4 more)

### Community 28 - "Plot Appearance Settings"
Cohesion: 0.05
Nodes (54): status_messages(), _assert_back(), _assert_hidden(), _curves(), _deliver(), _deliver_sensitivity(), _diluted_session(), _numbers() (+46 more)

### Community 29 - "Parameter Summary Formatting"
Cohesion: 0.03
Nodes (41): ParamKind, _axis(), badge(), _count(), curve(), Curve, deviance(), failed_sentence() (+33 more)

### Community 30 - "DBA Assay Model"
Cohesion: 0.03
Nodes (38): AnalysisForm, _heatmap(), _plain(), test_a_fixed_seed_must_be_a_whole_number_the_analysis_accepts(), test_a_heatmap_axis_reaching_zero_at_its_span_blocks_the_run_naming_it_and_the_span(), test_a_heatmap_axis_stated_in_its_own_unit_against_a_zero_value_is_left_to_input_uncertainty(), test_a_new_run_going_is_said_only_where_run_state_shows(), test_a_run_stopped_during_its_elasticity_refits_shows_no_nan_and_says_only_that_it_stopped() (+30 more)

### Community 31 - "Dye-Alone Calibration Assay"
Cohesion: 0.04
Nodes (15): MeasurementReader, ResultWriter, format_channel_label(), save_results(), get_reader(), get_writer(), register_reader(), register_writer() (+7 more)

### Community 32 - "Error Model Entry Form"
Cohesion: 0.05
Nodes (50): fit_profile(), rows(), q_min(), _make_ida_data(), test_ida_projection_residual_is_the_model_residual_with_dilution(), _demo_ms(), _hg2_ms(), _homoscedastic() (+42 more)

### Community 33 - "Base Assay Class"
Cohesion: 0.04
Nodes (41): test_the_misfit_rate_is_named_by_the_test_that_ran(), addition_coverage(), addition_misfit(), addition_misstated(), agreement(), aware_coverage(), aware_coverage_by_entry_error(), before_after() (+33 more)

### Community 34 - "User-Facing Labels"
Cohesion: 0.03
Nodes (20): AxisScale, Button, card_edge(), card_fill(), Figure, on_card(), _over(), primary_button() (+12 more)

### Community 35 - "Validation Coverage Checks"
Cohesion: 0.04
Nodes (30): plot_appearance_note(), PlotAppearance, plot_appearance_default(), set_plot_appearance_default(), import_appearance(), import_results(), _read_results_file(), test_a_duplicate_session_takes_the_appearance_of_the_one_it_copies() (+22 more)

### Community 36 - "Fit Diagnostics Serialization"
Cohesion: 0.04
Nodes (20): _in_file(), load_measurements(), test_import_of_a_file_written_before_the_arithmetic_marker_is_shown_as_stored(), test_import_of_a_released_per_replicate_file_says_why_its_numbers_changed(), _demo(), fits(), TestBMGDetection, TestBMGRoundTripAfterConcentrationFix (+12 more)

### Community 37 - "Ensemble Statistics and Metrics"
Cohesion: 0.03
Nodes (19): _canonical_unit(), fmt_bound_estimate(), fmt_interval_html(), fmt_unit_html(), _interval_text(), plain_label(), replicate_summary(), _subscript() (+11 more)

### Community 38 - "Validation Store Tests"
Cohesion: 0.04
Nodes (10): _more_sessions(), _open_window(), _action(), FittingMainWindow, released(), _Sidebar, UpdateCheckWorker, test_load_data_offers_the_demo_and_fills_the_empty_session_on_screen() (+2 more)

### Community 39 - "Path Problem Geometry"
Cohesion: 0.05
Nodes (18): density(), _on_one_path(), _one_step_p(), _Point, _Problem, held(), held(), stacked() (+10 more)

### Community 40 - "Confidence Verdict Rejections"
Cohesion: 0.03
Nodes (27): FittingSession, make_session(), build(), qapp(), session(), session(), boundary(), _broken() (+19 more)

### Community 41 - "Dark Mode Appearance"
Cohesion: 0.05
Nodes (5): _edit(), edit(), _format_remaining(), _release(), retire()

### Community 42 - "Dataset Loading"
Cohesion: 0.05
Nodes (41): Conflict, FitDiagnostics, MisfitTest, Verdict, verdict(), test_moved_inputs_the_test_did_not_reject_quote_the_test_not_a_bound(), test_moved_inputs_without_a_conflict_list_their_shifts_unflagged(), test_the_status_bar_names_the_test_a_rejected_model_failed_and_not_the_verdict() (+33 more)

### Community 43 - "Shared and Addition Errors"
Cohesion: 0.05
Nodes (28): _again_on_display(), main(), _open_menu(), _point_at(), _pointer(), render(), render_all(), render_screen() (+20 more)

### Community 44 - "1:2 Host-Guest Assay"
Cohesion: 0.04
Nodes (16): _clear(), ConfidenceView, gap(), gap(), _legend(), ProfileFigure, RegionFigure, _drawn_at() (+8 more)

### Community 45 - "Validation Data Generation"
Cohesion: 0.06
Nodes (6): DownloadWorker, badge(), _os_label(), _pick_asset(), UpdateAvailableDialog, legend_marks()

### Community 46 - "Main Window Sessions"
Cohesion: 0.05
Nodes (31): test_a_change_in_how_a_row_is_generated_or_scored_retires_the_rows(), test_a_field_named_as_ignored_does_not_decide_the_exit_status(), test_a_field_one_run_writes_and_the_other_does_not_is_a_difference(), test_a_field_that_moved_is_named_with_its_case_and_seed(), test_a_half_written_line_costs_its_own_row_and_no_other(), test_a_key_only_one_run_holds_is_not_compared(), test_a_quantity_neither_run_could_produce_is_not_a_difference(), test_a_resumed_run_computes_only_the_missing_rows() (+23 more)

### Community 47 - "Ka Grid Intervals"
Cohesion: 0.06
Nodes (38): _replicate_additions(), addition_signal_loading(), _basis(), _factors(), inflation(), joint_inflation(), paule_mandel(), excess() (+30 more)

### Community 48 - "Measurement Set Tests"
Cohesion: 0.05
Nodes (43): appearance(), _contrast(), fusion(), _luminance(), restore_mode(), test_a_message_box_icon_stands_out_from_the_box_in_either_mode(), test_a_message_box_reads_in_either_mode(), test_the_mode_chosen_is_the_scheme_qt_draws_in_against_the_operating_system() (+35 more)

### Community 49 - "Session Fit and Export Actions"
Cohesion: 0.04
Nodes (31): _note(), _row(), SettingsWindow, worker_label(), appearance_mode(), check_for_updates(), _choice(), concentration_unit() (+23 more)

### Community 50 - "Session Editing and Status"
Cohesion: 0.04
Nodes (39): InputShift, test_a_conflict_lists_as_its_correction_only_the_inputs_it_judged(), test_moved_inputs_give_input_aware_beside_inputs_as_entered_with_one_power_of_ten(), test_moved_inputs_whose_test_could_not_run_say_they_were_not_tested_and_why(), _over_white(), _replicates_on_bound(), _show(), _shown_fits() (+31 more)

### Community 51 - "Confidence View"
Cohesion: 0.05
Nodes (21): create_dba_dye_to_host(), DBAAssay, H2GAssay, X(), TestDBAQuantityConditions, _h2g(), test_dba_projection_residual_is_the_model_residual_with_dilution(), TestDBAFailFast (+13 more)

### Community 52 - "GUI Layout Tests"
Cohesion: 0.05
Nodes (28): Dataset, _format_of(), _from_file(), _make_ms(), _slice_channel(), SourceFile, _unit_token(), _unreadable() (+20 more)

### Community 53 - "Binding Conditions Entry"
Cohesion: 0.06
Nodes (13): _escape(), fmt_misfit(), fmt_shift(), verdict_sentence(), _diagnostics(), _f_test(), _runs(), _shift() (+5 more)

### Community 54 - "Binding Help and Tests"
Cohesion: 0.05
Nodes (30): Budget, BudgetRow, baseline_fit(), heatmap_result(), ranged_result(), shared_source_result(), sobol_result(), stopped_result() (+22 more)

### Community 55 - "Validation Scenario Grids"
Cohesion: 0.04
Nodes (34): _check_design_size(), _count_on_bound(), sobol_design(), sobol_indices_from_outputs(), sobol_indices_with_ci(), estimate_of(), quantities(), SobolEstimate (+26 more)

### Community 56 - "Session Display State"
Cohesion: 0.04
Nodes (5): PlotHeader, ProgressLine, ReadoutCard, Segmented, Slider

### Community 57 - "Reference Interval Validation"
Cohesion: 0.04
Nodes (31): test_a_row_of_stated_additions_carries_the_factor_each_interval_was_widened_by(), interval(), region(), replace_replicates(), test_a_cell_is_judged_against_its_own_cut_off(), test_a_cell_the_model_could_not_be_solved_in_is_outside_the_region(), test_a_connected_interval_covers_what_lies_between_its_edges(), test_a_ka_the_model_could_not_be_solved_at_is_not_accepted() (+23 more)

### Community 58 - "Validation Run Jobs"
Cohesion: 0.05
Nodes (37): _dye_alone_help(), help_html(), section_html(), _concentration_keys(), _form(), test_a_binding_constant_is_entered_in_inverse_molar(), test_a_bound_set_from_code_is_the_very_number_it_was_written_from(), test_a_condition_that_cannot_be_used_is_named_and_reaches_no_fit_as_a_number() (+29 more)

### Community 59 - "Conflict Verdict Sentences"
Cohesion: 0.06
Nodes (30): test_the_fit_is_told_the_addition_error_the_scenario_states_and_no_other(), test_an_id_names_exactly_one_scenario(), test_every_shared_source_case_states_the_same_model_the_entries_come_from(), test_the_input_aware_noise_law_grid_states_its_inputs_and_replicates_them(), Validation README, fit_measurement_set, addition_aware_grid(), addition_grid() (+22 more)

### Community 60 - "Sobol Sensitivity Indices"
Cohesion: 0.06
Nodes (26): test_a_case_stops_only_once_every_check_reading_it_has_passed_as_well(), rows(), test_a_check_reads_only_the_cases_it_names(), test_a_family_is_pooled_over_the_seeds_every_one_of_its_cases_reached(), test_a_family_one_of_whose_cases_has_no_rows_is_not_published_as_the_family_s_rate(), test_a_filter_prints_the_matching_cases_and_says_that_it_did(), test_a_filter_that_matches_nothing_reads_no_rows_at_all(), test_a_filtered_check_that_reads_its_parent_whole_says_so_rather_than_naming_no_cases() (+18 more)

### Community 61 - "Interval Inflation Factor"
Cohesion: 0.06
Nodes (3): _count(), EmptyView, _shortcut()

### Community 62 - "Binding Form Model"
Cohesion: 0.08
Nodes (26): _equal(), TitrationData, TitrationPlot, _axes(), _many(), test_grey_draws_every_replicate_in_one_colour(), test_twelve_replicates_take_twelve_colours_and_the_next_ones_the_next_shape(), _data() (+18 more)

### Community 63 - "Session Model State"
Cohesion: 0.05
Nodes (28): _overlay_data(), qapp(), test_every_painted_component_of_the_fitted_demo_gets_its_room_and_no_plot_header_is_cut(), _wait(), qapp(), test_every_menu_of_the_fitted_demo_fits_its_rows_and_its_window_and_marks_its_choice(), _wait(), settle() (+20 more)

### Community 64 - "Interval Chart Widget"
Cohesion: 0.06
Nodes (26): stylesheet(), _close(), contrast(), _controls(), delta_e2000(), _ink(), _lab(), literals() (+18 more)

### Community 65 - "Binding View"
Cohesion: 0.06
Nodes (26): export_results(), _colours(), _drawn_text(), _fitted(), _import(), _items(), _marks(), _painted() (+18 more)

### Community 66 - "Sensitivity View Blocks"
Cohesion: 0.08
Nodes (7): _clear(), IndexLegend, SensitivityView, choose_source(), choose_target(), update(), _widget()

### Community 67 - "Validation Scenario IDs"
Cohesion: 0.06
Nodes (9): _sample_dataframe(), _sample_measurement_set(), TestDataAccess, TestFingerprint, TestImmutability, TestReplicaManagement, TestSetConcentrations, TestToAssay (+1 more)

### Community 68 - "Validation Statistics Ladder"
Cohesion: 0.05
Nodes (7): SessionModel, test_no_signal_reaches_an_edit_that_takes_no_argument_directly(), make_model(), build(), make_model(), build(), view()

### Community 69 - "EnSight File Reader"
Cohesion: 0.07
Nodes (6): EnsightReader, _minimal_ensight(), _read_legacy_var_signal(), TestDispatch, TestParsing, TestSniffing

### Community 70 - "Binding View Tests"
Cohesion: 0.09
Nodes (11): _common_fields(), fit_measurement_set_per_replica(), clean_pr_result(), _config(), _ida_conditions(), _ida_ms(), noisy_pr_result(), _replaced() (+3 more)

### Community 71 - "BMG Workbook Parser"
Cohesion: 0.07
Nodes (27): JointRegion, ProfileResult, ProfileSet, stepped(), _show(), test_a_fit_with_no_binding_constant_says_there_is_nothing_to_profile(), test_a_fit_with_no_profile_and_no_data_asks_for_the_data_before_the_fit(), test_a_profile_that_failed_says_why_in_plain_words_beside_the_readings() (+19 more)

### Community 72 - "Fit and Import Actions"
Cohesion: 0.06
Nodes (24): _magnitude(), state_binding(), _tab_order(), test_a_condition_that_cannot_be_read_shows_no_number_under_input_uncertainty(), test_a_dye_alone_file_sets_the_signal_bounds_to_what_it_measured(), test_a_dye_alone_file_the_data_checks_refuse_is_named_with_the_refusal_itself(), test_a_stock_typed_in_its_field_reaches_the_fit_in_the_unit_shown(), test_each_bound_field_is_named_with_the_glossary_name_and_its_unit() (+16 more)

### Community 73 - "Jasco File Reader"
Cohesion: 0.07
Nodes (14): ExportMultipleDialog, _row(), export_batch(), ExportableArtefact, _data(), test_export_prefix_is_reused_only_for_the_same_dataset(), test_the_batch_export_writes_the_titration_of_fit_results(), dialog() (+6 more)

### Community 74 - "Titration Simulation"
Cohesion: 0.07
Nodes (17): Criterion, _compare(), _list_cases(), _list_checks(), main(), _chance_fail(), _criterion_text(), _family() (+9 more)

### Community 75 - "Input Uncertainty Controls"
Cohesion: 0.05
Nodes (21): id_digest(), test_a_field_that_changes_the_data_changes_the_id(), test_a_noise_floor_says_nothing_without_noise_that_grows_with_the_signal(), test_a_scenario_refuses_a_stock_that_says_nothing(), test_a_scenario_refuses_departing_replicates_that_are_not_a_minority(), test_every_case_of_a_check_has_its_own_id(), test_every_check_either_runs_cases_or_reads_another_checks_rows(), test_every_named_grid_keeps_the_ids_its_rows_are_stored_under() (+13 more)

### Community 76 - "Saved Figure Tests"
Cohesion: 0.07
Nodes (12): IDAAssay, _diluted_data(), test_a_diluted_fit_with_a_shared_source_is_read_back_as_the_fit_it_was(), _wait_until(), test_a_replicate_the_baseline_left_out_enters_no_perturbed_fit(), batch(), _deliver_new_fit(), TestIDAQuantityConditions (+4 more)

### Community 77 - "Reader Registry Protocol"
Cohesion: 0.06
Nodes (16): HelpWindow, _topic_style(), help_off_screen(), _plain(), test_each_settings_side_panel_is_explained_in_its_section(), test_every_link_to_the_help_raises_the_one_window_at_its_section(), test_every_section_uses_one_heading_convention(), test_every_section_with_a_demo_plot_ends_on_its_demo_ida_example() (+8 more)

### Community 78 - "Measurements View"
Cohesion: 0.10
Nodes (4): _caption(), _column(), SimulationView, _widget()

### Community 80 - "Dilution Recovery Fitting"
Cohesion: 0.08
Nodes (18): test_the_budget_row_estimates_the_quantities_it_labels(), test_the_budget_row_names_every_quantity_the_application_prints(), test_the_spread_left_without_a_source_is_read_off_the_first_order_index(), blocking_cases(), blocking_row(), budget_labels(), budget_row(), coverage_cases() (+10 more)

### Community 81 - "Variable Projection Profiles"
Cohesion: 0.07
Nodes (18): _count_thresholds(), _ladder_by_paths(), test_a_case_that_is_exactly_nominal_is_failed_about_one_time_in_fifty(), test_a_coverage_rate_fails_only_when_the_draws_put_it_below_the_level(), test_a_coverage_rate_the_data_put_above_bradley_s_far_end_is_a_pass_called_conservative(), test_a_ladder_of_one_stage_is_one_look(), test_a_lower_limit_claim_is_the_same_rule_the_other_way_round(), test_a_test_at_the_5_per_cent_level_fails_only_when_it_rejects_too_often() (+10 more)

### Community 82 - "Graph CI Workflow"
Cohesion: 0.09
Nodes (4): JascoReader, _minimal_jasco(), TestParsing, TestSniffing

### Community 83 - "Session Lifecycle Tests"
Cohesion: 0.10
Nodes (18): theme(), _accent_pixels(), check_window(), _name(), open_menu(), open_sections(), openers(), problems() (+10 more)

### Community 84 - "Results Serialization Tests"
Cohesion: 0.09
Nodes (4): _InputRow, _SourceRow, UncertaintyView, test_every_control_locks_while_a_run_reads_the_statement()

### Community 85 - "Build and Release Workflow"
Cohesion: 0.05
Nodes (36): concurrency, group, env, ANTHROPIC_API_KEY, ANTHROPIC_MODEL, GRAPHIFY_NO_BACKUP, PYTHONHASHSEED, default (+28 more)

### Community 86 - "Confidence View Tests"
Cohesion: 0.17
Nodes (24): test_the_image_tool_of_the_titration_saves_the_plot(), four_replicates(), _ancestors(), _assert_revealed(), _callout_action(), _disturb(), _link(), _placeholder_concentrations() (+16 more)

### Community 87 - "Uncertainty View Tests"
Cohesion: 0.10
Nodes (7): BindingView, _BoundRow, _caption(), _clear(), _ConditionRow, _grid(), _name()

### Community 88 - "Session Export Actions"
Cohesion: 0.10
Nodes (25): held(), second(), _axis(), _column_rank(), _on_box(), reference_intervals(), bound_closes(), bounded() (+17 more)

### Community 89 - "Addition Error Validation"
Cohesion: 0.06
Nodes (35): runs-on, steps, strategy, jobs, build, publish_release, os, name (+27 more)

### Community 90 - "Replica Signal Access"
Cohesion: 0.09
Nodes (6): HeatmapFigure, IndexChartView, paint_index_bar(), paint_whisker(), SampleHistogram, x_of()

### Community 91 - "Z-Score Replica Filter"
Cohesion: 0.10
Nodes (20): _additions_only_fit(), _aware_fit(), _profile(), _show(), _shown(), _split_fit(), test_a_closed_end_far_below_the_others_never_reads_zero(), test_a_constant_with_no_interval_is_named_beside_the_one_drawn() (+12 more)

### Community 92 - "Fit View Reproduction"
Cohesion: 0.10
Nodes (14): axis_text_problems(), check(), clashing_names(), cut_axis_text(), cut_headers(), cut_labels(), cut_sideways(), interactive() (+6 more)

### Community 93 - "CSV File Reader"
Cohesion: 0.08
Nodes (14): _header_comment(), _iter_points(), write_measurements_csv(), write_measurements_txt(), build_artefacts(), _write_raw_csv(), _write_raw_txt(), _write_results_csv() (+6 more)

### Community 94 - "Plot Zoom Navigation"
Cohesion: 0.11
Nodes (21): export_results_csv(), diagnostic_cells(), ends(), number(), _csv_rows(), _result(), test_csv_carries_both_intervals_and_what_the_diagnostics_say(), test_csv_carries_the_design_effect_of_each_interval_and_one_where_nothing_widened_it() (+13 more)

### Community 96 - "Imported Result Verification"
Cohesion: 0.09
Nodes (11): _addition_loading(), _aware_params(), _diagnose(), _fit_weighted(), _misfit(), _point_weights(), _runs_covariance(), _wrap_params_as_quantities() (+3 more)

### Community 97 - "Concentration Vector IO"
Cohesion: 0.08
Nodes (4): Checkbox, Dropdown, _rich_document(), rich_width()

### Community 98 - "Tab-Separated Reader Writer"
Cohesion: 0.08
Nodes (22): top(), residual(), test_a_gap_inside_one_search_cell_is_reported_as_the_fixed_input_interval_reports_it(), test_an_accepted_stretch_inside_one_search_cell_extends_the_interval_as_far_as_the_fixed_input_one(), test_an_accepted_stretch_past_a_step_of_the_cut_off_is_inside_the_input_aware_interval_too(), _vanishing(), _grid_projection(), _independent_one_ka() (+14 more)

### Community 99 - "Fit Results View"
Cohesion: 0.10
Nodes (8): _extract_metadata(), _find_bmg_sheet(), _find_header_row(), is_bmg_workbook(), parse_bmg_workbook(), XlsxReader, TestBMGParse, TestBMGParseSynthetic

### Community 100 - "Main Window Views"
Cohesion: 0.08
Nodes (10): test_what_is_drawn_keys_the_measurement_and_what_is_stated_keys_the_case(), test_a_replicate_that_departs_from_the_rest_reaches_the_key_its_measurements_hang_on(), test_a_scenario_refuses_a_shared_source_it_cannot_carry(), test_a_shared_source_reaches_the_entry_stream_and_the_row_key(), test_leaving_the_stock_undeclared_keeps_the_titration_and_changes_the_fit(), test_the_dilution_of_a_titration_reaches_the_key_its_measurements_hang_on(), test_the_noise_structure_of_a_titration_reaches_the_key_its_measurements_hang_on(), _additions_token() (+2 more)

### Community 101 - "Results File Provenance Checks"
Cohesion: 0.11
Nodes (5): GDAAssay, TestGDAQuantityConditions, _gda(), TestBaseAssayContracts, TestGDAFailFast

### Community 102 - "Session Model Consistency Tests"
Cohesion: 0.14
Nodes (8): prepare_plot_data(), _noisy_ms(), _per_replicate_record(), _simple_fit_result(), _simple_ms(), TestMeanFollowsTheFittedReplicates, TestPrepPlotDataFits, TestPrepPlotDataReplicas

### Community 103 - "Parameter Summary Reporting"
Cohesion: 0.10
Nodes (4): _as_float(), TxtReader, TxtWriter, TestTxtReader

### Community 104 - "Background Sensitivity Runner"
Cohesion: 0.09
Nodes (18): FitCancelled, watchful_fit(), run(), watchful_sensitivity(), run(), window(), slow_fit(), fake() (+10 more)

### Community 105 - "Help Window Text"
Cohesion: 0.09
Nodes (3): NavItem, SectionHeader, SessionSwitcher

### Community 106 - "Measurement Identity Keys"
Cohesion: 0.12
Nodes (13): _assay(), _binary_free_host(), _competitive_free_host(), balance(), _decades_off(), _dye_signal(), _generate(), _stepwise_free_ligand() (+5 more)

### Community 107 - "Concentration Data Validation"
Cohesion: 0.11
Nodes (13): load_measurements_multi(), _jasco(), test_channel_file_rejected(), test_duplicate_stems_disambiguated(), test_empty_paths_raises(), test_heterogeneous_declared_units_converted_before_stack(), test_mismatched_grid_rejected(), test_mismatched_point_counts_rejected() (+5 more)

### Community 108 - "Multi-File Replicate Loading"
Cohesion: 0.08
Nodes (15): _cut_interval(), _interval(), edge(), _ka_grid(), _read_steps(), halve(), _scan_turns(), scan() (+7 more)

### Community 109 - "Fit Result Serialization"
Cohesion: 0.12
Nodes (15): _per_replicate_result(), _renamed(), _replica(), _table_rows(), test_csv_counts_replicate_fits_that_ran_to_a_bound_and_leaves_them_out_of_the_statistics(), test_csv_replicate_columns_come_from_the_replicates_own_fits(), test_reports_of_an_imported_fit_name_its_replicates_as_fit_details_does(), test_the_replicate_table_writes_a_p_value_at_either_end_as_its_bound() (+7 more)

### Community 110 - "Empty States and Demo"
Cohesion: 0.08
Nodes (4): projectable(), _problem_list(), Refusal, test_before_an_analysis_sensitivity_names_only_the_steps_still_to_take()

### Community 111 - "Concentration Grid Editing"
Cohesion: 0.11
Nodes (13): Place, Change, _cue(), _fitted(), _same(), session(), test_fit_results_and_plot_appearance_draw_one_plot_whatever_the_replicate_display(), test_measurements_draws_the_same_points_raw_with_no_curve() (+5 more)

### Community 112 - "Slider Knob Scaling"
Cohesion: 0.12
Nodes (5): end_text(), Knob, _three_figures(), unit_text(), _KnobRow

### Community 113 - "GUI Layout Rule Checks"
Cohesion: 0.08
Nodes (15): test_a_results_file_carries_what_widened_the_interval_back_into_the_report(), test_txt_report_does_not_ask_for_more_data_where_the_model_has_no_solution(), test_txt_report_log_row_is_the_interval_read_on_a_log_scale(), test_txt_report_names_the_conditions_as_the_panel_does_in_the_units_it_reads_them_in(), test_txt_report_of_a_file_without_diagnostics_claims_none(), test_txt_report_of_a_fit_of_one_signal_has_no_replicate_table(), test_txt_report_of_a_fit_with_constant_totals_says_nothing_about_dilution(), test_txt_report_puts_the_interval_beside_the_estimate() (+7 more)

### Community 114 - "GUI Render Test Helpers"
Cohesion: 0.09
Nodes (13): coverage_rows(), jobs(), test_a_case_that_fails_at_the_first_stage_goes_on_to_the_next(), test_a_case_whose_rate_has_passed_stops_where_it_is(), test_a_job_that_dies_is_stored_as_an_error_under_its_own_key(), test_a_one_step_null_case_can_fail_alone_and_pass_only_in_its_pooled_row(), test_a_pool_that_never_finishes_a_row_ends_the_run_rather_than_looping(), test_a_run_takes_the_cases_whose_id_one_expression_matches() (+5 more)

### Community 115 - "Value and Interval Formatting"
Cohesion: 0.11
Nodes (5): extract_concentrations_from_file(), read_raw_concentrations(), save_concentration_vector(), TestConcentrationRoundTrip, TestExtractConcentrations

### Community 116 - "Simulation View"
Cohesion: 0.11
Nodes (15): _data(), _import(), _shown(), test_a_dilution_difference_without_data_reads_as_a_sentence(), test_import_of_a_file_without_a_replicate_record_names_the_selection_when_refused(), test_import_of_a_fit_made_on_the_loaded_data_is_shown_unchanged(), test_import_of_an_older_per_replicate_file_recomputes_its_quality_on_the_used_replicates(), test_import_of_results_that_cannot_be_checked_on_the_loaded_data_says_so() (+7 more)

### Community 117 - "Simulation Plots and Overlay"
Cohesion: 0.13
Nodes (4): menu(), PlotAppearanceView, body(), _widget()

### Community 119 - "Update Check Lifecycle Tests"
Cohesion: 0.10
Nodes (14): _input_aware_result(), _prose(), test_a_split_conditional_interval_is_marked_in_both_exports(), test_the_report_of_an_imported_result_says_what_the_fit_said(), test_the_test_readings_wrap_to_the_report_s_margin_under_their_column(), test_txt_report_gives_the_verdict_with_both_misfit_tests_and_the_conflict(), test_txt_report_leads_the_diagnostics_with_the_verdict_in_a_few_words(), test_txt_report_of_a_file_without_intervals_says_why_there_are_none() (+6 more)

### Community 120 - "Fit Cancellation Test Stubs"
Cohesion: 0.10
Nodes (7): SensitivityRunError, SensitivityWorker, test_worker_delivers_a_held_back_count_as_soon_as_a_cancel_is_seen(), run(), test_worker_reports_an_unexpected_failure_in_plain_words(), written(), test_worker_throttles_progress_but_never_drops_the_last_count()

### Community 122 - "Session Model Rule Tests"
Cohesion: 0.13
Nodes (8): _case(), compute(), _error_row(), _execute(), _ladder(), _one_pool(), run(), TimeLimit

### Community 124 - "Replicate Outlier Detection"
Cohesion: 0.10
Nodes (3): session_model(), test_a_copy_of_a_session_carries_its_simulation_settings(), window()

### Community 125 - "Update Check and Download"
Cohesion: 0.12
Nodes (10): checks(), dialogs(), _ScriptedCheck, _settle(), _SlowToEnd, test_a_check_that_reported_is_deleted_only_once_its_thread_has_ended(), test_a_finished_check_lets_go_of_itself_and_not_of_the_check_that_replaced_it(), test_asking_for_a_check_while_one_is_running_says_so() (+2 more)

### Community 126 - "Download Worker Dialog"
Cohesion: 0.14
Nodes (3): TestFitViewAtMovedInputs, signal(), TestTheParametersTheLackOfFitTestCounts

### Community 127 - "Session Copy and Cancellation"
Cohesion: 0.10
Nodes (10): fmt_value(), headline_interval(), number(), fmt(), shared_power(), Marker, _reading_marker(), number() (+2 more)

### Community 129 - "Analysis Configuration and Simulation"
Cohesion: 0.17
Nodes (11): _button(), _offered_folders(), _on_screen(), test_a_save_offers_the_folder_of_the_data_it_was_made_from(), test_every_empty_view_offers_load_data_and_the_demo_and_draws_no_bare_axes(), test_no_view_says_there_is_no_analysis_while_it_runs(), test_no_view_says_there_is_no_fit_while_the_fit_runs(), test_the_demo_action_loads_and_fits_in_the_same_session() (+3 more)

### Community 130 - "Validation Check Rows"
Cohesion: 0.12
Nodes (6): concentration_problem(), at(), _molar_text(), _no_measurements(), _whose(), InvalidData

### Community 131 - "Reference F-Test Profiles"
Cohesion: 0.14
Nodes (5): drop(), commit(), SliderEnd, commit(), SliderEndOutline

### Community 132 - "Dropdown Widget"
Cohesion: 0.13
Nodes (5): _Boundary, install_exception_hook(), log_dir(), unexpected(), launch()

### Community 133 - "Session Data and Replicates"
Cohesion: 0.13
Nodes (10): _stepwise(), test_csv_carries_the_one_step_p_on_the_second_constant_and_the_reference_of_the_misfit_test(), test_csv_names_the_f_reference_and_leaves_it_blank_for_the_runs_test(), test_txt_report_names_the_bound_a_side_rests_on_instead_of_reporting_a_limit(), test_txt_report_of_a_dye_alone_calibration_has_no_noise_line(), test_txt_report_of_a_fit_that_took_the_inputs_as_entered_has_one_interval(), test_txt_report_of_a_result_that_records_no_law_says_so(), test_txt_report_says_a_lack_of_fit_p_value_was_simulated_where_it_was() (+2 more)

### Community 134 - "Titration Data and Plot Axes"
Cohesion: 0.14
Nodes (10): _settings_at_end(), test_add_files_adds_replicates_to_the_session_on_screen(), test_duplicate_opens_a_session_stating_everything_the_original_states_and_holding_no_results(), test_loading_into_a_new_session_and_choosing_no_file_leaves_the_sessions_as_they_were(), test_the_number_shortcuts_reach_the_sessions_in_order(), test_the_side_panel_toggle_hides_the_side_panel_of_every_view(), test_the_view_on_screen_is_kept_across_sessions_and_its_selection_holds(), window() (+2 more)

### Community 137 - "Session Closing Tests"
Cohesion: 0.13
Nodes (7): _evaluate(), test_a_batch_over_worker_processes_leaves_this_process_uncapped(), test_a_job_that_fails_outright_stops_the_batch_at_once_in_plain_words(), test_a_stop_is_answered_while_the_pool_is_still_starting(), test_a_stopped_batch_drops_the_fits_it_had_queued(), test_a_worker_started_under_the_cap_inherits_it(), _thread_limits()

### Community 138 - "Main Window Tests"
Cohesion: 0.15
Nodes (9): _two_ka_per_replica(), _fitted(), saved(), session(), _svg_text(), test_a_saved_fit_carries_the_legend_the_curve_and_the_summary(), test_a_saved_fit_of_two_binding_constants_states_both(), test_measurements_saves_the_raw_titration_with_its_legend_and_no_fit() (+1 more)

### Community 139 - "Units and Fit Pipeline Design"
Cohesion: 0.17
Nodes (16): Binding model view, Fit results view, Help window, Input-aware, Input uncertainty view, Inputs as entered, Ka confidence view, Measurements view (+8 more)

### Community 140 - "Fit Worker Cleanup Tests"
Cohesion: 0.15
Nodes (3): menu_html(), MenuColumns, shortcut_text()

### Community 142 - "Shared Error Sources"
Cohesion: 0.18
Nodes (4): is_newer(), newest_release(), test_a_beta_build_is_offered_the_newest_published_release_beta_or_stable(), TestIsNewer

### Community 143 - "Budget Validation Cases"
Cohesion: 0.16
Nodes (3): test_the_primary_action_offers_stop_while_a_fit_runs(), test_a_stopping_run_says_so_on_the_status_bar_and_not_its_counts(), test_new_data_discards_a_run_still_going()

### Community 144 - "Conditional Fit Results Tests"
Cohesion: 0.14
Nodes (6): _live_texts(), test_no_live_text_names_machinery_the_app_does_not_have(), test_the_architecture_table_names_every_pipeline_module(), test_the_documents_name_the_fit_the_app_performs(), test_the_scan_reaches_the_texts_a_reader_and_the_program_depend_on(), test_the_validation_readme_lists_every_check_with_its_claim_and_criterion()

### Community 145 - "Datasets and Design System"
Cohesion: 0.21
Nodes (4): qapp(), demo(), _free_dropped_widgets(), qapp()

### Community 147 - "Results Export and Import"
Cohesion: 0.18
Nodes (4): readout_value(), species_groups(), qapp(), test_the_help_examples_are_the_numbers_demo_ida_shows()

### Community 148 - "Files Table Widget"
Cohesion: 0.19
Nodes (6): _laid_out_width(), _shown_text(), test_a_shared_source_named_in_one_long_word_is_shown_whole(), test_fit_details_fit_the_side_panel_at_its_least_width_beside_the_scroll_bar(), test_the_titration_header_keeps_its_room_with_several_fits_shown(), _window()

### Community 149 - "Species Readout Widget"
Cohesion: 0.19
Nodes (6): _holding(), _inconsistencies(), _signals(), test_an_edit_is_said_once(), test_every_notification_finds_the_model_consistent(), test_no_view_raises_and_each_draws_once()

### Community 151 - "Input-Aware Documentation Tests"
Cohesion: 0.18
Nodes (4): icon(), pixmap(), svg(), test_every_icon_is_valid_svg()

### Community 153 - "Slider Widget"
Cohesion: 0.20
Nodes (4): FitWorker, test_a_worker_failure_names_the_step_and_the_log(), test_a_fit_the_pipeline_refuses_is_reported_in_its_own_words(), raising()

### Community 154 - "Titration Plot Widget"
Cohesion: 0.17
Nodes (4): test_a_scenario_refuses_an_input_its_assay_does_not_have(), test_the_error_model_carries_the_specs_and_the_shared_sources_the_scenario_states(), range_spec_grid(), SpecEntry

### Community 155 - "Lack-of-Fit Parameter Tests"
Cohesion: 0.18
Nodes (11): DBA host-to-dye titration data, Dye-alone calibration data, GDA titration data, IDA titration data, Data meta data readme, Dye-alone linear fit results, SupraSimFit design system, One meaning per colour principle (+3 more)

### Community 156 - "Per-Replicate Fit Recovery"
Cohesion: 0.18
Nodes (11): Bates & Watts 1988, BindFit, F-Test Profile Confidence Interval, Joint Confidence Region of Two Constants, Profile of Association Constant, Raue et al. 2009, Buehler 1959, Closed-Interval Coverage Judgement (+3 more)

### Community 157 - "Uncertainty Spread Bars"
Cohesion: 0.18
Nodes (11): Cochran 1941, Design Effect Widening of the Cut-Off, Hadi & Simonoff 1993, Paule & Mandel 1982, Rao & Scott 1984, Replicates Averaged, Not Pooled, Replicate Test (Forward Search and Cochran's Test), addition-coverage check (+3 more)

### Community 158 - "Word-Breaking Label"
Cohesion: 0.25
Nodes (3): _Accepter, _Fallback, _Rejecter

### Community 159 - "Fit Config Serialization"
Cohesion: 0.24
Nodes (5): _bounded_solve(), _rank(), test_the_reference_counts_in_n_minus_p_only_what_its_best_fit_fitted(), test_the_reference_counts_no_binding_constant_its_best_fit_left_on_a_bound_of_the_box(), test_the_reference_cuts_a_one_ka_profile_at_the_plain_f_test_where_its_fit_pins_a_coefficient()

### Community 160 - "Result Mismatch Notes"
Cohesion: 0.24
Nodes (5): test_a_pooling_row_carries_the_three_intervals_its_table_reads(), test_a_row_without_a_reference_carries_the_keys_of_the_question_it_was_asked(), agreement_row(), pooling_row(), _row()

### Community 161 - "Conditions Form Layout"
Cohesion: 0.22
Nodes (10): Pint units audit, au = [signal] dimension fix, core/units.py (reference), core/pipeline/fit_pipeline.py (reference), core/optimizer/scaling.py _scale_factor (reference), test_registry_units.py (reference), Pint practical reference, Never to_base_units for concentration (+2 more)

### Community 163 - "Fit Refusal Messages"
Cohesion: 0.27
Nodes (3): side(), _SidePanel, _View

### Community 165 - "Simulated Truth Conditions"
Cohesion: 0.20
Nodes (4): store(), results(), code_copy(), results()

### Community 166 - "Plot Zoom and Pan"
Cohesion: 0.24
Nodes (4): _figures(), margins(), test_a_figure_head_too_narrow_for_its_legend_puts_it_under_the_title_at_the_right(), test_every_saved_figure_has_the_one_margin_round_its_head_and_plots()

### Community 168 - "Test Store Fixtures"
Cohesion: 0.20
Nodes (5): facts(), test_a_closed_interval_that_misses_the_truth_is_counted_over_every_fit(), test_a_closed_lower_edge_of_the_second_constant_above_the_truth_is_counted_whatever_the_upper_side_does(), test_the_coverage_of_a_weighted_fit_is_split_by_how_far_its_weights_spread(), test_the_one_step_null_judges_a_second_constant_closed_below()

### Community 169 - "Replicate Statistics Round Trip"
Cohesion: 0.22
Nodes (4): _rest_coefficients(), _rest_on_bounds(), test_a_constant_rests_on_its_bound_only_where_the_objective_there_is_no_higher_than_where_the_search_stopped(), rest()

### Community 170 - "Interval Widening Reasons"
Cohesion: 0.25
Nodes (9): Random Error of Each Titrant Addition, Dilution of Fixed Totals by Titrant Stock, Scrambled Sobol' Blocks with Jackknife SE, Scaling Identity and Elasticities, Shared Error Sources, Sobol' 2001, Sobol' Variance Decomposition, dilution-coverage check (+1 more)

### Community 171 - "Parameter Bound Entry"
Cohesion: 0.33
Nodes (4): _heatmap(), _ida_ms(), test_a_run_is_not_refused_because_the_interval_of_a_fit_would_be(), test_the_run_starts_from_the_fit_at_the_inputs_as_entered()

### Community 172 - "Sidebar and Status Bar"
Cohesion: 0.28
Nodes (6): fake_fit(), test_run_intervals_leave_out_rows_without_a_fit(), fake_fit(), log_ka(), outputs(), test_sobol_indices_split_the_variance_of_log_ka()

### Community 173 - "Bound Estimate Formatting"
Cohesion: 0.22
Nodes (4): test_the_ignored_dilution_grid_fits_the_titrations_the_declared_grid_measures(), dilution_grid(), dilution_ignored_grid(), fixed_concentrations()

### Community 174 - "Error Warning Handling"
Cohesion: 0.25
Nodes (5): figure_head(), PlotHeader, PlotNavigation, Plots (Design §7), Saved figure

### Community 175 - "Side Panel Label Width"
Cohesion: 0.25
Nodes (4): _diluted_shared_result(), test_csv_gives_a_shared_source_its_own_row_after_the_inputs(), test_txt_report_lists_a_shared_source_after_the_inputs_with_the_inputs_it_moves(), test_txt_report_says_the_titrant_diluted_the_sample_and_what_the_stock_held()

### Community 176 - "Session Settings"
Cohesion: 0.29
Nodes (5): _entered_accepts(), for_key(), accepts(), accepts(), _reported_accepts()

### Community 177 - "Plot Export Components"
Cohesion: 0.29
Nodes (7): Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save), Forward Modeling Approach, Golub & Pereyra 1973, Mass Balance Equations, Monotone Newton Root-Finding for Free Concentration, Signal Coefficient Degeneracy, Variable Projection Fit

### Community 178 - "Stepwise Assay Registration"
Cohesion: 0.33
Nodes (7): Input Conflict Statistic, DynaFit, Hodges & Sargent 2001, Input-Aware Penalised Profile Interval, Verdict (Holm Step-Down), conflict-null check, input-aware-coverage check

### Community 180 - "Replica Display Labels"
Cohesion: 0.29
Nodes (7): SupraSimFit Readme, data/Readme.md (reference), docs/scientific-summary.md (reference), Sinn et al. 2019 CB8 indicator-displacement assay, Sinn et al. 2020 guest-displacement assay, SupraSimFit desktop app, validation/README.md (reference)

### Community 183 - "Replicate Fit Quality Scores"
Cohesion: 0.33
Nodes (6): Lack-of-Fit F Test and Runs Test, Two-Component Noise Law from Replicates, Physical Constraints on Parameter Signs, Rocke & Lorenzato 1995, lof-null check, noise-law-coverage check

### Community 186 - "Forward Model Equilibrium Checks"
Cohesion: 0.33
Nodes (3): fingerprint(), test_different_seeds_draw_different_titrations(), test_the_same_scenario_and_seed_give_the_same_data_in_a_fresh_process()

### Community 198 - "Dialog Recording Fixtures"
Cohesion: 0.50
Nodes (3): _on_bound_result(), test_csv_writes_no_number_for_an_estimate_on_its_search_bound_or_for_an_open_end(), test_txt_report_writes_an_estimate_on_its_search_bound_as_the_limit_the_data_set()

### Community 200 - "Solver Speciation Robustness Tests"
Cohesion: 0.67
Nodes (3): Andrews & Cheng 2012, One-Step Pretest for Second Constant, one-step-null check

### Community 204 - "Sobol Sensitivity Analysis"
Cohesion: 0.67
Nodes (3): Bradley 1978, Robustness?, Bradley's Liberal Criterion with Clopper-Pearson Limits, Seed Ladder 100 -> 200 -> 400

## Ambiguous Edges - Review These
- `Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save)` → `Variable Projection Fit`  [AMBIGUOUS]
  docs/fitting_workflow.jpg · relation: conceptually_related_to

## Knowledge Gaps
- **58 isolated node(s):** `uv`, `fitting-app`, `SimulationForm`, `Input uncertainty view`, `Two-part noise law var(y)=floor²+(proportional·y)²` (+53 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3940 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **69 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AssayType` connect `Results CSV Export` to `Error Model Sources`, `Reference Screen Rendering`, `Fit Diagnostics Statistics`, `Theme and Figure Painting`, `Linearised Projected Fits`, `Titration Data and Plot Axes`, `IDA Assay Fitting Pipeline`, `Export Multiple Dialog`, `Input Uncertainty Specs`, `Main Window Tests`, `Sensitivity Result Formatting`, `Button and Checkbox Widgets`, `Hidden Fits Tests`, `Menu and Popover Painting`, `Variance Budget Computation`, `Budget Validation Cases`, `Joint Confidence Region`, `Painted Text and Axes`, `Noise Law Model`, `Files Table Widget`, `Simulation Settings`, `Budget and Analysis Form`, `Validation Table Tests`, `Plot Appearance Settings`, `Parameter Summary Formatting`, `Input-Aware Fitting`, `Error Model Entry Form`, `Result Mismatch Notes`, `Fit Diagnostics Serialization`, `Ensemble Statistics and Metrics`, `Confidence Verdict Rejections`, `Dataset Loading`, `Validation Data Generation`, `Ka Grid Intervals`, `Measurement Set Tests`, `Session Editing and Status`, `Confidence View`, `Binding Help and Tests`, `Reference Interval Validation`, `Validation Run Jobs`, `Session Model State`, `R² Formatting`, `Binding View`, `Validation Statistics Ladder`, `Binding View Tests`, `Fit and Import Actions`, `Jasco File Reader`, `Saved Figure Tests`, `Reader Registry Protocol`, `Confidence View Tests`, `Z-Score Replica Filter`, `Tab-Separated Reader Writer`, `Results File Provenance Checks`, `Empty States and Demo`, `Concentration Grid Editing`, `Simulation Plots and Overlay`, `Sensitivity Worker Processes`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 203 inferred relationships involving `AssayType` (e.g. with `BaseAssay` and `DBAAssay`) actually correct?**
  _`AssayType` has 203 INFERRED edges - model-reasoned connections that need verification._
- **What connects `uv`, `fitting-app`, `SimulationForm` to the rest of the system?**
  _58 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Error Model Sources` be split into smaller, more focused modules?**
  _Cohesion score 0.018459867885259253 - nodes in this community are weakly interconnected._
- **Why does `Theme` connect `User-Facing Labels` to `Reference F-Test Profiles`, `Dilution Conditions`, `Session Data Edits and Clearing`, `Fit Result Container`, `Documentation Currency Tests`, `Measurement Set Container`, `Profile Likelihood Fitting`, `Data Preprocessing Pipeline`, `Render Harness Tests`, `Validation Store Tests`, `Plot Zoom and Pan`, `1:2 Host-Guest Assay`, `Validation Data Generation`, `Measurement Set Tests`, `Session Editing and Status`, `DBA Forward Model Tests`, `Session Display State`, `Data Load Integrity Tests`, `Binding Form Model`, `Interval Chart Widget`, `Binding View`, `Sensitivity View Blocks`, `BMG Workbook Parser`, `Measurements View`, `Session Lifecycle Tests`, `Replica Signal Access`, `Concentration Vector IO`, `Help Window Text`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `ErrorModel` (e.g. with `FitConfig` and `_fitted_offsets()`) actually correct?**
  _`ErrorModel` has 17 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save)` and `Variable Projection Fit`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._