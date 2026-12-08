# Graph Report - SupraSimFit  (2026-12-08)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 9572 nodes · 26289 edges · 263 communities (177 shown, 86 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 2530 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5ffdd75e`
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
- Unit Display Formatting
- Validation Check Rows
- Reference F-Test Profiles
- Session Data and Replicates
- Titration Data and Plot Axes
- Dilution Conditions
- Session Data Edits and Clearing
- Session Closing Tests
- Main Window Tests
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
- Stepwise Reference Solve
- Dialog Recording Fixtures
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
- Replicate Outlier Detection
- Weak Second Step Design
- Second Constant Pretest
- Diagnostic P-Values
- Slider Value Setting
- Session Views Package
- Titrant Perturbation Check
- Replicate Exclusion Check
- Combined Test Findings
- Combined Misfit Verdict
- Profile Cut-off Threshold
- Ka Acceptance Interval
- Profile Curve Rendering
- App Theme Source
- App Window Theme
- Titration Fit Plot
- Fit Quality Statistics
- fitting-app
- Tryptamine expected FL test data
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
- `test_a_duplicate_session_takes_the_appearance_of_the_one_it_copies()` --uses--> `Change`  [INFERRED]
  tests/unit/gui/test_plot_appearance.py → gui/session_model.py
- `test_setting_an_appearance_says_so_once_and_setting_it_again_says_nothing()` --uses--> `Change`  [INFERRED]
  tests/unit/gui/test_plot_appearance.py → gui/session_model.py
- `curve()` --calls--> `Curve`  [INFERRED]
  tests/unit/gui/test_results.py → gui/confidence.py
- `scores_off_by()` --indirect_call--> `released()`  [INFERRED]
  tests/unit/test_released_results.py → gui/main_window.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Evidence-stage measurement runs and their scripts** — docs_testing_evidence_r5_timing_run, docs_testing_evidence_r2_coverage_run, docs_testing_evidence_r3_sysmon_crosscheck, docs_testing_evidence_attribution_plugin, docs_testing_evidence_scripts_durations, docs_testing_evidence_scripts_coverage_tables [EXTRACTED 0.85]
- **Ka confidence interval construction** — docs_scientific_summary_f_test_interval, docs_scientific_summary_design_effect, docs_scientific_summary_input_aware_interval, docs_scientific_summary_one_step_pretest, docs_scientific_summary_noise_law [EXTRACTED 0.85]
- **How a validation rate is judged** — validation_readme_bradley_criterion, validation_readme_clopper_pearson, validation_readme_ladder, validation_readme_operating_characteristic, validation_readme_ladder_operating_characteristic [EXTRACTED 0.85]
- **Rates no validation check claims, deferred to issues** — docs_testing_properties_sm_6, docs_testing_properties_nl_5, docs_testing_properties_issue65, docs_testing_properties_issue66 [EXTRACTED 0.90]
- **Saved figure export pipeline** — docs_design_design_saved_figure, docs_design_design_export_stacked, docs_design_design_export_widget, docs_design_design_figure_head [EXTRACTED 0.90]
- **Model checking verdict combining misfit and conflict tests** — docs_scientific_summary_verdict, docs_scientific_summary_lack_of_fit, docs_scientific_summary_conflict_statistic, docs_scientific_summary_input_aware_interval [EXTRACTED 0.90]
- **Property sections supporting the paper's eight claims** — docs_testing_properties_claim_mapping, docs_testing_properties_section_d_fit, docs_testing_properties_section_e_noise_law, docs_testing_properties_section_f_intervals, docs_testing_properties_section_g_input_aware, docs_testing_properties_section_h_additions, docs_testing_properties_section_j_sensitivity, docs_testing_properties_section_k_simulation [EXTRACTED 0.90]
- **Governance rules of the test-suite pass** — docs_testing_status_pr_checks, docs_testing_brief_what_stays_unchanged, docs_testing_brief_scientific_tolerances, docs_testing_brief_defect_policy, docs_testing_status_heavy_run_policy [INFERRED 0.75]
- **Example assay datasets** — data_dba_system_host_to_dye, data_gda_system, data_ida_system, data_dye_alone [INFERRED 0.80]
- **Checks fit through the interface's own calls** — validation_readme_fit_measurement_set, validation_readme_fit_measurement_set_per_replica, validation_readme_fit_profile [INFERRED 0.80]

## Communities (263 total, 86 thin omitted)

### Community 0 - "Error Model Sources"
Cohesion: 0.02
Nodes (143): ErrorModel, InputSpec, spec_fraction(), SensitivityConfig, SensitivityMode, AnalysisForm, restate(), _grid() (+135 more)

### Community 1 - "Assay Module Definitions"
Cohesion: 0.02
Nodes (76): DyeAloneAssay, H2GAssay, MeasurementSet, linear_signal(), bounds_from_dye_alone(), _excluded_reason(), fit_assay(), fit_linear_assay() (+68 more)

### Community 2 - "Reference Screen Rendering"
Cohesion: 0.02
Nodes (108): AssayMetadata, get_metadata(), list_assay_types(), aware(), dba_signal(), moved_series(), test_a_diluting_titrant_moves_the_series_and_dilutes_the_sample_by_the_volume_added(), test_a_row_of_stated_additions_carries_the_factor_each_interval_was_widened_by() (+100 more)

### Community 3 - "Fit Diagnostics Statistics"
Cohesion: 0.02
Nodes (106): addition_noise_covariance(), AdditionDraws, conflict_added(), conflict_p_value(), conflict_reference(), conflict_test(), _count_runs(), _covariance_root() (+98 more)

### Community 4 - "Theme and Figure Painting"
Cohesion: 0.02
Nodes (77): budget_of(), BudgetRow, _density_ratio(), elasticities(), elasticity_perturbations(), homogeneity_sum(), homogeneity_tolerance(), identity_applies() (+69 more)

### Community 5 - "Linearised Projected Fits"
Cohesion: 0.04
Nodes (96): AssayType, Projection, _make_gda_data(), test_one_ka_intervals_cover_the_true_ka_at_about_the_stated_rate(), test_stepwise_constants_are_recovered_from_noisy_data_across_the_default_box(), _residual_agrees(), test_given_the_weights_and_design_effect_a_fit_ran_with_the_profile_is_that_fit(), _engine_and_reference() (+88 more)

### Community 6 - "Input-Aware Fitting"
Cohesion: 0.03
Nodes (81): is_shared(), SensitivityResult, fmt_param(), fmt_param_plain(), superscript(), _assay(), _axis_value(), badge() (+73 more)

### Community 7 - "IDA Assay Fitting Pipeline"
Cohesion: 0.02
Nodes (67): test_the_misfit_rate_is_named_by_the_test_that_ran(), coverage_rows(), jobs(), test_a_case_stops_only_once_every_check_reading_it_has_passed_as_well(), test_a_case_that_fails_at_the_first_stage_goes_on_to_the_next(), test_a_case_whose_rate_has_passed_stops_where_it_is(), test_a_job_that_dies_is_stored_as_an_error_under_its_own_key(), test_a_one_step_null_case_can_fail_alone_and_pass_only_in_its_pooled_row() (+59 more)

### Community 8 - "Export Multiple Dialog"
Cohesion: 0.03
Nodes (63): _bootstrap_ratios(), _basis(), _factors(), paule_mandel(), excess(), forms(), residual_space(), _shares() (+55 more)

### Community 9 - "Input Uncertainty Specs"
Cohesion: 0.03
Nodes (85): at_edge(), AwareFit, AwareProfile, AwareResult, conflict(), _excess(), fit_jacobian(), input_aware() (+77 more)

### Community 10 - "Results CSV Export"
Cohesion: 0.03
Nodes (67): HG2Assay, IDAAssay, _resolve_bounds(), fit_profile(), _make_hg2_data(), _make_ida_data(), _homoscedastic(), _projection() (+59 more)

### Community 11 - "Sensitivity Result Formatting"
Cohesion: 0.03
Nodes (56): _count_thresholds(), _ladder_by_paths(), test_a_case_that_is_exactly_nominal_is_failed_about_one_time_in_fifty(), test_a_coverage_rate_fails_only_when_the_draws_put_it_below_the_level(), test_a_coverage_rate_the_data_put_above_bradley_s_far_end_is_a_pass_called_conservative(), test_a_ladder_of_one_stage_is_one_look(), test_a_lower_limit_claim_is_the_same_rule_the_other_way_round(), test_a_test_at_the_5_per_cent_level_fails_only_when_it_rejects_too_often() (+48 more)

### Community 12 - "Button and Checkbox Widgets"
Cohesion: 0.04
Nodes (28): _add_grid_line(), apply_plot_theme(), axis_box(), fit_line(), _follow_ticks_with_grid(), update(), least_height(), px() (+20 more)

### Community 13 - "Hidden Fits Tests"
Cohesion: 0.04
Nodes (13): Grid, Noise, SimulationForm, SimulationProblem, test_a_single_replicate_or_a_lawless_overlay_is_refused_in_plain_words(), test_a_stated_stock_dilutes_the_totals_the_stock_lacks_through_the_fitters_forward_model(), test_choosing_dilution_offers_a_stock_ten_times_the_highest_titrant_concentration_of_the_grid(), test_every_model_opens_on_a_curve_with_every_species_coloured() (+5 more)

### Community 14 - "Menu and Popover Painting"
Cohesion: 0.04
Nodes (56): appearance(), _equal(), power_of_ten(), TitrationData, TitrationPlot, test_choosing_a_model_in_its_menu_reaches_the_session(), move_pointer(), test_before_any_fit_the_view_says_what_to_do_with_the_platform_s_shortcut() (+48 more)

### Community 15 - "Variance Budget Computation"
Cohesion: 0.04
Nodes (49): Change, _laid_out_width(), _on_bound(), _over_white(), _replicates_on_bound(), _show(), _shown_fits(), _shown_text() (+41 more)

### Community 16 - "Fit Result Container"
Cohesion: 0.04
Nodes (41): _fitted_offsets(), _parameter_vector(), _record_assay(), _reproduces(), _unmarked_slack(), verify_imported_result(), _absolute_tolerance_host(), aware_data() (+33 more)

### Community 17 - "Joint Confidence Region"
Cohesion: 0.04
Nodes (37): AdditionError, constraints(), shared_key(), SharedSource, source_problems(), specs_from_dict(), specs_to_dict(), validate() (+29 more)

### Community 18 - "Ka Profile Intervals"
Cohesion: 0.04
Nodes (17): InvalidData, MeasurementReader, ResultWriter, JascoReader, save_results(), get_reader(), get_writer(), register_reader() (+9 more)

### Community 19 - "Painted Text and Axes"
Cohesion: 0.04
Nodes (49): fake_run(), state_dilution(), _deliver_sensitivity(), _load(), _session(), _settle(), _start(), _state_an_uncertainty() (+41 more)

### Community 20 - "Noise Law Model"
Cohesion: 0.03
Nodes (39): dba_complex(), dba_signal_at(), fingerprint(), test_a_diluted_titration_is_measured_on_the_totals_each_point_carries(), test_a_diluted_titration_is_the_curve_the_assay_itself_draws(), test_a_noise_floor_joins_the_proportional_part_in_quadrature(), test_a_noisy_replicate_carries_three_times_the_noise_of_the_others(), test_a_planted_misfit_leaves_the_model_behind() (+31 more)

### Community 21 - "Simulation Settings"
Cohesion: 0.04
Nodes (28): badge(), Callout, canvas_section(), card_edge(), card_fill(), _card_rule(), copyable(), EmptyState (+20 more)

### Community 22 - "Profile Likelihood Fitting"
Cohesion: 0.04
Nodes (41): and_join(), _display_label(), fmt_estimate(), fmt_rmse(), fmt_value(), accepted_stretches(), callouts(), CalloutSpec (+33 more)

### Community 23 - "Measurement Set Container"
Cohesion: 0.05
Nodes (40): Conflict, FitDiagnostics, MisfitTest, rejections(), Verdict, verdict(), test_the_status_bar_names_the_test_a_rejected_model_failed_and_not_the_verdict(), test_a_conflict_is_called_out_about_the_inputs_together_with_the_way_to_review_it() (+32 more)

### Community 24 - "Card and Label Widgets"
Cohesion: 0.04
Nodes (35): ParameterSummary, fmt_against(), fmt_bound_note(), fmt_concentration(), fmt_interval_plain(), fmt_percent(), fmt_r2(), fmt_unit_pretty() (+27 more)

### Community 25 - "Budget and Analysis Form"
Cohesion: 0.06
Nodes (11): _Boundary, install_exception_hook(), log_dir(), unexpected(), launch(), badge(), _held(), legend_marks() (+3 more)

### Community 26 - "Validation Table Tests"
Cohesion: 0.03
Nodes (18): AxisScale, Button, Figure, PaintedNote, PaintedText, primary_button(), ShiftBar, SpreadBar (+10 more)

### Community 27 - "Data Preprocessing Pipeline"
Cohesion: 0.03
Nodes (30): FittingSession, make_session(), build(), qapp(), session(), session(), boundary(), _broken() (+22 more)

### Community 28 - "Plot Appearance Settings"
Cohesion: 0.04
Nodes (35): reports_conditional(), _axis(), callouts(), _count(), curve(), Curve, deviance(), failed_sentence() (+27 more)

### Community 29 - "Parameter Summary Formatting"
Cohesion: 0.04
Nodes (50): ConditionalFit, KaInterval, _bump_profile(), _crossings(), _pixel(), stepped(), test_a_constant_its_bounds_fix_has_no_profile_plot(), test_a_drop_close_to_minus_100_percent_is_not_rounded_to_it() (+42 more)

### Community 30 - "DBA Assay Model"
Cohesion: 0.04
Nodes (36): FitResult, fit_replica_ids(), input_replica_ids(), replica_order(), _legacy_input_ids(), badge(), _ka_keys(), _rest() (+28 more)

### Community 31 - "Dye-Alone Calibration Assay"
Cohesion: 0.05
Nodes (18): density(), _on_one_path(), _one_step_p(), _Point, _Problem, held(), held(), stacked() (+10 more)

### Community 32 - "Error Model Entry Form"
Cohesion: 0.04
Nodes (30): PlotAppearance, export_results(), import_appearance(), test_a_duplicate_session_takes_the_appearance_of_the_one_it_copies(), test_a_record_stating_a_replicate_colour_this_version_does_not_offer_is_refused(), test_a_record_that_leaves_a_field_out_keeps_the_built_in_choice_for_it(), test_a_record_this_version_cannot_draw_is_refused_in_plain_words(), test_a_refusal_names_the_values_a_record_may_hold() (+22 more)

### Community 33 - "Base Assay Class"
Cohesion: 0.04
Nodes (23): Amount, binding_constants(), _bound_text(), ConditionEntry, _entry(), _write(), decimal_text(), field_text() (+15 more)

### Community 34 - "User-Facing Labels"
Cohesion: 0.04
Nodes (9): _and_list(), BaseAssay, _conc(), _aware_params(), _fit_weighted(), _point_weights(), _titrant_stock(), _wrap_params_as_quantities() (+1 more)

### Community 35 - "Validation Coverage Checks"
Cohesion: 0.05
Nodes (15): Checkbox, _focus_ring(), _menu_command(), _menu_separator(), MenuRow, OutlineButton, paint_popover(), paint_raised() (+7 more)

### Community 36 - "Fit Diagnostics Serialization"
Cohesion: 0.03
Nodes (31): Budget, _plain(), test_a_new_run_going_is_said_only_where_run_state_shows(), test_a_shared_source_and_the_additions_are_ranked_beside_the_inputs(), test_a_spread_no_run_could_pin_down_says_so_instead_of_writing_nan(), test_a_stopped_run_counts_its_samples_in_the_blocks_it_kept(), test_a_total_order_drawn_below_its_first_order_is_explained_by_the_whiskers(), test_a_withheld_constant_gets_its_reason_and_none_of_its_numbers() (+23 more)

### Community 37 - "Ensemble Statistics and Metrics"
Cohesion: 0.05
Nodes (11): _more_sessions(), _open_window(), FittingMainWindow, released(), UpdateCheckWorker, test_load_data_offers_the_demo_and_fills_the_empty_session_on_screen(), test_the_number_shortcuts_reach_the_sessions_in_order(), test_the_switcher_lists_every_session_and_choosing_one_puts_it_on_screen() (+3 more)

### Community 38 - "Validation Store Tests"
Cohesion: 0.05
Nodes (41): _decades_apart(), _reference(), _stepwise(), test_a_coefficient_the_minimum_holds_on_its_bound_is_not_counted_in_either_computation(), test_a_constant_whose_objective_falls_to_its_bound_rests_on_it_in_both_computations(), test_a_second_step_the_data_show_keeps_its_lower_limit(), test_an_input_known_to_a_vanishing_sigma_gives_the_interval_of_exact_inputs(), test_data_with_one_binding_step_give_the_second_constant_no_lower_limit() (+33 more)

### Community 39 - "Path Problem Geometry"
Cohesion: 0.05
Nodes (14): _config_to_dict(), _finite_or_none(), offsets_held_at_zero(), summarize_parameters(), TestReplicateColumns, _interval(), _replica(), _sample_fit_result() (+6 more)

### Community 40 - "Confidence Verdict Rejections"
Cohesion: 0.05
Nodes (5): _edit(), edit(), _format_remaining(), _release(), retire()

### Community 41 - "Dark Mode Appearance"
Cohesion: 0.04
Nodes (10): _sample_dataframe(), _sample_measurement_set(), TestConstruction, TestDataAccess, TestFingerprint, TestImmutability, TestReplicaManagement, TestSetConcentrations (+2 more)

### Community 42 - "Dataset Loading"
Cohesion: 0.07
Nodes (38): _overlay_data(), _settings_at_end(), test_no_tick_label_of_the_empty_titration_is_cut_at_an_edge(), test_every_link_to_the_help_raises_the_one_window_at_its_section(), test_add_files_adds_replicates_to_the_session_on_screen(), test_loading_into_a_new_session_and_choosing_no_file_leaves_the_sessions_as_they_were(), test_the_side_panel_toggle_hides_the_side_panel_of_every_view(), test_the_view_on_screen_is_kept_across_sessions_and_its_selection_holds() (+30 more)

### Community 43 - "Shared and Addition Errors"
Cohesion: 0.06
Nodes (32): theme(), qapp(), test_every_painted_component_of_the_fitted_demo_gets_its_room_and_no_plot_header_is_cut(), _wait(), qapp(), test_every_menu_of_the_fitted_demo_fits_its_rows_and_its_window_and_marks_its_choice(), _wait(), _accent_pixels() (+24 more)

### Community 44 - "1:2 Host-Guest Assay"
Cohesion: 0.04
Nodes (6): NavItem, ProgressLine, ReadoutCard, SectionHeader, Segmented, SessionSwitcher

### Community 45 - "Validation Data Generation"
Cohesion: 0.05
Nodes (26): _again_on_display(), main(), _open_menu(), _point_at(), _pointer(), render(), render_all(), render_screen() (+18 more)

### Community 46 - "Main Window Sessions"
Cohesion: 0.05
Nodes (20): _cut_interval(), _interval(), edge(), _ka_grid(), residual(), q(), refined(), _read_steps() (+12 more)

### Community 47 - "Ka Grid Intervals"
Cohesion: 0.04
Nodes (31): _note(), plot_appearance_note(), _row(), SettingsWindow, worker_label(), appearance_mode(), _choice(), concentration_unit() (+23 more)

### Community 48 - "Measurement Set Tests"
Cohesion: 0.05
Nodes (27): Dataset, _format_of(), _from_file(), _make_ms(), _slice_channel(), SourceFile, _unit_token(), _csv() (+19 more)

### Community 49 - "Session Fit and Export Actions"
Cohesion: 0.04
Nodes (14): competitive_signal_point(), dba_signal(), gda_signal(), ida_signal(), TestCompetitiveBoundaries, TestCompetitiveModels, TestDBAModel, TestExtremeInputs (+6 more)

### Community 50 - "Session Editing and Status"
Cohesion: 0.05
Nodes (37): _dye_alone_help(), help_html(), parse_number(), assay_class(), _concentration_keys(), _form(), test_a_binding_constant_is_entered_in_inverse_molar(), test_a_bound_set_from_code_is_the_very_number_it_was_written_from() (+29 more)

### Community 51 - "Confidence View"
Cohesion: 0.06
Nodes (35): status_messages(), _data(), dialogs(), diluted_fit(), diluted_fitted(), fit(), _import(), _shown() (+27 more)

### Community 52 - "GUI Layout Tests"
Cohesion: 0.07
Nodes (33): _replicate_additions(), inflation(), joint_inflation(), replicate_scatter_ssr(), addition_loading(), perturb_titrant(), _require_rising(), _addition_covariance() (+25 more)

### Community 53 - "Binding Conditions Entry"
Cohesion: 0.05
Nodes (13): menu_html(), MenuColumns, shortcut_text(), space(), clear_names(), HeatmapFigure, IndexChartView, paint_index_bar() (+5 more)

### Community 54 - "Binding Help and Tests"
Cohesion: 0.05
Nodes (17): _header_comment(), _iter_points(), write_measurements_csv(), write_measurements_txt(), load_measurements(), TestBMGDetection, TestBMGRoundTripAfterConcentrationFix, TestMeasurementWriters (+9 more)

### Community 55 - "Validation Scenario Grids"
Cohesion: 0.05
Nodes (3): BindingForm, dye_alone_keys(), test_every_field_shows_a_number_one_way_and_reads_back_both_ways_a_number_is_written()

### Community 56 - "Session Display State"
Cohesion: 0.05
Nodes (7): CompactIntervals, Field, FileCard, ValueTag, font(), FilesTable, test_an_interval_chart_never_draws_two_tick_labels_into_each_other()

### Community 57 - "Reference Interval Validation"
Cohesion: 0.05
Nodes (16): _addition_loading(), _diagnose(), _misfit(), _runs_covariance(), addition_signal_loading(), _linearised(), _edges(), _fixed_inputs() (+8 more)

### Community 58 - "Validation Run Jobs"
Cohesion: 0.06
Nodes (8): Header, _clear(), ConfidenceView, gap(), gap(), _legend(), ProfileFigure, RegionFigure

### Community 59 - "Conflict Verdict Sentences"
Cohesion: 0.06
Nodes (19): create_dba_dye_to_host(), create_dba_host_to_dye(), DBAAssay, _assay(), _binary_free_host(), _competitive_free_host(), balance(), _decades_off() (+11 more)

### Community 60 - "Sobol Sensitivity Indices"
Cohesion: 0.06
Nodes (34): _assert_back(), _assert_hidden(), _curves(), _deliver(), _diluted_session(), _numbers(), _shown_session(), test_a_concentration_edited_and_typed_back_restores_the_fit() (+26 more)

### Community 61 - "Interval Inflation Factor"
Cohesion: 0.05
Nodes (5): _common_fields(), TestSerialization, test_a_condition_with_no_known_unit_is_refused(), test_a_diluted_file_read_and_written_again_is_the_same_record(), test_the_file_survives_being_read_and_written_again()

### Community 62 - "Binding Form Model"
Cohesion: 0.04
Nodes (24): id_digest(), test_a_field_that_changes_the_data_changes_the_id(), test_a_noise_floor_says_nothing_without_noise_that_grows_with_the_signal(), test_a_replicate_that_departs_from_the_rest_reaches_the_key_its_measurements_hang_on(), test_a_scenario_refuses_a_stock_that_says_nothing(), test_a_scenario_refuses_an_input_its_assay_does_not_have(), test_a_scenario_refuses_departing_replicates_that_are_not_a_minority(), test_an_id_names_exactly_one_scenario() (+16 more)

### Community 63 - "Session Model State"
Cohesion: 0.05
Nodes (26): _draw(), rows(), _with_points(), _cochran_limit(), _follow_curves(), _ka_text(), _nearer_bound(), limited_by() (+18 more)

### Community 64 - "Interval Chart Widget"
Cohesion: 0.06
Nodes (23): _alike(), _at_most(), conflict_note(), _conflict_text(), _consistent_text(), fmt_log10(), fmt_sci(), fmt_shifts() (+15 more)

### Community 65 - "Binding View"
Cohesion: 0.05
Nodes (7): SessionModel, test_before_an_analysis_sensitivity_names_only_the_steps_still_to_take(), make_model(), build(), make_model(), build(), view()

### Community 66 - "Sensitivity View Blocks"
Cohesion: 0.07
Nodes (8): BarChip, _clear(), IndexLegend, SensitivityView, choose_source(), choose_target(), update(), _widget()

### Community 67 - "Validation Scenario IDs"
Cohesion: 0.09
Nodes (9): _escape(), fmt_shift(), verdict_sentence(), _diagnostics(), _f_test(), _shift(), TestFmtShift, TestVerdictHeadline (+1 more)

### Community 68 - "Validation Statistics Ladder"
Cohesion: 0.07
Nodes (21): _all_valid(), _competitive_free_host(), _competitive_speciation(), _competitive_species_grid(), dba_species(), gda_species(), h2g_signal(), h2g_species() (+13 more)

### Community 69 - "EnSight File Reader"
Cohesion: 0.06
Nodes (25): _colours(), _drawn_text(), _fitted(), _import(), _items(), _marks(), _painted(), _swatch() (+17 more)

### Community 70 - "Binding View Tests"
Cohesion: 0.07
Nodes (37): ida_species(), _dba(), _diluted(), _dye_alone(), _hg2(), _ida(), _same(), test_a_one_concentration_assay_refuses_its_only_concentration_as_contents() (+29 more)

### Community 71 - "BMG Workbook Parser"
Cohesion: 0.05
Nodes (26): sobol_design(), sobol_indices_from_outputs(), quantities(), _check_against_loop(), _ishigami(), _ishigami_outputs(), _ishigami_truth(), _jackknife_by_loop() (+18 more)

### Community 72 - "Fit and Import Actions"
Cohesion: 0.07
Nodes (28): _on_bound_result(), _per_replicate_result(), _replica(), _result(), test_csv_counts_replicate_fits_that_ran_to_a_bound_and_leaves_them_out_of_the_statistics(), test_csv_names_the_replicates_by_id_without_the_loaded_order(), test_the_replicate_table_writes_a_p_value_at_either_end_as_its_bound(), test_the_report_wraps_to_one_width_and_gives_each_reason_once() (+20 more)

### Community 73 - "Jasco File Reader"
Cohesion: 0.09
Nodes (28): SpecKind, _assert_spec(), _conditions(), _ida(), test_a_condition_below_zero_is_named_so_and_never_called_0(), test_a_condition_shown_in_another_unit_leaves_the_stated_uncertainty_exactly_as_it_was(), test_a_condition_that_cannot_be_read_is_named_so_and_never_called_0(), test_a_conversion_needing_an_entered_value_waits_for_one_and_blocks_the_fit_meanwhile() (+20 more)

### Community 74 - "Titration Simulation"
Cohesion: 0.07
Nodes (7): _focus_in(), hide_title_text(), _Popover, reveal(), RevealMark, _scroll_area_of(), TitleBarArea

### Community 75 - "Input Uncertainty Controls"
Cohesion: 0.07
Nodes (26): stylesheet(), _close(), contrast(), _controls(), delta_e2000(), _ink(), _lab(), literals() (+18 more)

### Community 77 - "Reader Registry Protocol"
Cohesion: 0.06
Nodes (14): fmt_bound_estimate(), fmt_misfit(), replicate_summary(), _runs(), test_a_log10_reading_is_never_written_coarser_than_the_spread_beside_it(), test_every_fitted_value_reads_to_three_significant_figures_with_its_zeros(), test_every_number_shown_is_written_in_the_notation_of_the_design(), test_fmt_sci_reads_plainly_at_every_magnitude() (+6 more)

### Community 78 - "Measurements View"
Cohesion: 0.07
Nodes (9): times_ten(), tick_label(), spread_pct(), _InputRow, _pct(), _SourceRow, span_text(), UncertaintyView (+1 more)

### Community 79 - "Plot Appearance Tests"
Cohesion: 0.07
Nodes (10): apply_preprocessing(), get_step(), PreprocessingStep, register_step(), bundled(), file_filter(), readable_extensions(), _unreadable() (+2 more)

### Community 80 - "Dilution Recovery Fitting"
Cohesion: 0.07
Nodes (6): EnsightReader, _minimal_ensight(), _read_legacy_var_signal(), TestDispatch, TestParsing, TestSniffing

### Community 81 - "Variable Projection Profiles"
Cohesion: 0.07
Nodes (14): ExportMultipleDialog, _row(), ExportRefused, export_batch(), ExportableArtefact, _data(), test_export_prefix_is_reused_only_for_the_same_dataset(), dialog() (+6 more)

### Community 82 - "Graph CI Workflow"
Cohesion: 0.09
Nodes (6): readout_value(), species_groups(), _caption(), _column(), SimulationView, _widget()

### Community 83 - "Session Lifecycle Tests"
Cohesion: 0.09
Nodes (23): competitive_species_point(), _assert_close(), _brackets_root(), _certify_free(), _check_competitive(), _check_stepwise(), _exact_root(), _host_balance() (+15 more)

### Community 84 - "Results Serialization Tests"
Cohesion: 0.08
Nodes (26): _as_count(), _build_assay(), build_concentration_vector(), simulate_dataset(), simulate_signal(), simulate_species(), two_part_sd(), ASDSE/SupraSimFit#65 (+18 more)

### Community 85 - "Build and Release Workflow"
Cohesion: 0.06
Nodes (16): HelpWindow, _topic_style(), section_html(), help_off_screen(), _plain(), test_each_settings_side_panel_is_explained_in_its_section(), test_every_section_uses_one_heading_convention(), test_every_section_with_a_demo_plot_ends_on_its_demo_ida_example() (+8 more)

### Community 86 - "Confidence View Tests"
Cohesion: 0.08
Nodes (3): _count(), InputEntry, _kind_name()

### Community 87 - "Uncertainty View Tests"
Cohesion: 0.07
Nodes (21): _magnitude(), state_binding(), _tab_order(), test_a_condition_that_cannot_be_read_shows_no_number_under_input_uncertainty(), test_a_dye_alone_file_sets_the_signal_bounds_to_what_it_measured(), test_a_dye_alone_file_the_data_checks_refuse_is_named_with_the_refusal_itself(), test_a_stock_typed_in_its_field_reaches_the_fit_in_the_unit_shown(), test_each_bound_field_is_named_with_the_glossary_name_and_its_unit() (+13 more)

### Community 89 - "Addition Error Validation"
Cohesion: 0.09
Nodes (22): _diluted_shared_result(), _input_aware_result(), _prose(), _stepwise(), test_csv_carries_the_one_step_p_on_the_second_constant_and_the_reference_of_the_misfit_test(), test_csv_leaves_the_conditional_end_empty_where_it_is_open(), test_csv_names_the_f_reference_and_leaves_it_blank_for_the_runs_test(), test_the_joint_region_of_a_pair_says_what_widened_it_in_the_report_and_carries_its_factor_in_the_csv() (+14 more)

### Community 90 - "Replica Signal Access"
Cohesion: 0.08
Nodes (24): ProfileResult, ProfileSet, assert_card_fits(), _show(), test_a_fit_with_no_binding_constant_says_there_is_nothing_to_profile(), test_a_fit_with_no_profile_and_no_data_asks_for_the_data_before_the_fit(), test_a_profile_that_failed_says_why_in_plain_words_beside_the_readings(), test_an_imported_result_with_no_data_says_its_numbers_were_not_checked() (+16 more)

### Community 91 - "Z-Score Replica Filter"
Cohesion: 0.08
Nodes (22): _button(), _offered_folders(), _on_screen(), test_a_save_offers_the_folder_of_the_data_it_was_made_from(), test_every_empty_view_offers_load_data_and_the_demo_and_draws_no_bare_axes(), test_export_several_offers_no_folder_of_the_bundled_examples(), test_no_save_after_the_demo_offers_a_folder_inside_the_app(), test_no_view_says_there_is_no_analysis_while_it_runs() (+14 more)

### Community 92 - "Fit View Reproduction"
Cohesion: 0.09
Nodes (4): AdditionsEntry, UncertaintyForm, test_an_assay_with_no_association_constant_states_nothing_and_says_why(), test_the_inputs_are_the_assays_perturbable_inputs_named_as_every_report_names_them()

### Community 93 - "CSV File Reader"
Cohesion: 0.08
Nodes (17): Test-suite evidence, evidence/scripts/attribution.py, docs/testing/evidence/data/, Functions no test calls, core/pipeline/sensitivity.py::_init_worker, line_tests.npz tests × statements matrix, Mutation testing with mutmut (dropped), What was not measured (+9 more)

### Community 94 - "Plot Zoom Navigation"
Cohesion: 0.07
Nodes (4): projectable(), _problem_list(), Refusal, test_the_help_examples_are_the_numbers_demo_ida_shows()

### Community 95 - "Per-Replicate Fit Tests"
Cohesion: 0.09
Nodes (7): BindingView, _BoundRow, _caption(), _clear(), _ConditionRow, _grid(), _name()

### Community 96 - "Imported Result Verification"
Cohesion: 0.08
Nodes (5): _in_file(), test_import_of_a_file_written_before_the_arithmetic_marker_is_shown_as_stored(), test_import_of_a_released_per_replicate_file_says_why_its_numbers_changed(), _grid(), TestRefusedData

### Community 97 - "Concentration Vector IO"
Cohesion: 0.05
Nodes (36): concurrency, group, env, ANTHROPIC_API_KEY, ANTHROPIC_MODEL, GRAPHIFY_NO_BACKUP, PYTHONHASHSEED, default (+28 more)

### Community 98 - "Tab-Separated Reader Writer"
Cohesion: 0.10
Nodes (15): axis_text_problems(), check(), clashing_names(), cut_axis_text(), cut_headers(), cut_labels(), cut_sideways(), interactive() (+7 more)

### Community 99 - "Fit Results View"
Cohesion: 0.06
Nodes (35): runs-on, steps, strategy, jobs, build, publish_release, os, name (+27 more)

### Community 100 - "Main Window Views"
Cohesion: 0.11
Nodes (8): prepare_plot_data(), _noisy_ms(), _per_replicate_record(), _simple_fit_result(), _simple_ms(), TestMeanFollowsTheFittedReplicates, TestPrepPlotDataFits, TestPrepPlotDataReplicas

### Community 101 - "Results File Provenance Checks"
Cohesion: 0.09
Nodes (9): describe(), describe_log10(), _at_bound(), _binding_constant_keys(), _ka_boxes(), parameters_on_bound(), _replicate_values(), TestDescribe (+1 more)

### Community 102 - "Session Model Consistency Tests"
Cohesion: 0.10
Nodes (20): _additions_only_fit(), _aware_fit(), _profile(), _show(), _shown(), _split_fit(), test_a_closed_end_far_below_the_others_never_reads_zero(), test_a_constant_with_no_interval_is_named_beside_the_one_drawn() (+12 more)

### Community 103 - "Parameter Summary Reporting"
Cohesion: 0.08
Nodes (19): InputShift, _conflicted(), test_a_conflict_lists_as_its_correction_only_the_inputs_it_judged(), test_moved_inputs_the_test_did_not_reject_quote_the_test_not_a_bound(), test_moved_inputs_whose_test_could_not_run_say_they_were_not_tested_and_why(), test_the_conflict_callout_opens_the_shifts_here_and_a_hidden_fit_says_only_why(), test_the_conflict_note_lists_where_the_correction_went_and_names_no_input_as_its_cause(), test_both_readings_write_their_value_in_tabular_figures() (+11 more)

### Community 105 - "Help Window Text"
Cohesion: 0.08
Nodes (6): ConcentrationGrid, drop(), commit(), SliderEnd, commit(), SliderEndOutline

### Community 106 - "Measurement Identity Keys"
Cohesion: 0.09
Nodes (19): export_results_csv(), diagnostic_cells(), ends(), number(), _csv_rows(), test_a_split_conditional_interval_is_marked_in_both_exports(), test_csv_carries_both_intervals_and_what_the_diagnostics_say(), test_csv_carries_the_interval_and_its_test() (+11 more)

### Community 107 - "Concentration Data Validation"
Cohesion: 0.10
Nodes (8): _extract_metadata(), _find_bmg_sheet(), _find_header_row(), is_bmg_workbook(), parse_bmg_workbook(), XlsxReader, TestBMGParse, TestBMGParseSynthetic

### Community 109 - "Fit Result Serialization"
Cohesion: 0.10
Nodes (4): _as_float(), TxtReader, TxtWriter, TestTxtReader

### Community 110 - "Empty States and Demo"
Cohesion: 0.11
Nodes (13): load_measurements_multi(), _jasco(), test_channel_file_rejected(), test_duplicate_stems_disambiguated(), test_empty_paths_raises(), test_heterogeneous_declared_units_converted_before_stack(), test_mismatched_grid_rejected(), test_mismatched_point_counts_rejected() (+5 more)

### Community 111 - "Concentration Grid Editing"
Cohesion: 0.09
Nodes (28): Binding model view, Fit results view, Help window, Input-aware, Input uncertainty view, Inputs as entered, Ka confidence view, Measurements view (+20 more)

### Community 112 - "Slider Knob Scaling"
Cohesion: 0.11
Nodes (5): extract_concentrations_from_file(), read_raw_concentrations(), save_concentration_vector(), TestConcentrationRoundTrip, TestExtractConcentrations

### Community 113 - "GUI Layout Rule Checks"
Cohesion: 0.11
Nodes (4): menu(), PlotAppearanceView, body(), _widget()

### Community 114 - "GUI Render Test Helpers"
Cohesion: 0.10
Nodes (18): test_a_gap_inside_one_search_cell_is_reported_as_the_fixed_input_interval_reports_it(), test_an_accepted_stretch_inside_one_search_cell_extends_the_interval_as_far_as_the_fixed_input_one(), test_an_accepted_stretch_past_a_step_of_the_cut_off_is_inside_the_input_aware_interval_too(), _vanishing(), _grid_projection(), _independent_one_ka(), solve(), verdict() (+10 more)

### Community 115 - "Value and Interval Formatting"
Cohesion: 0.15
Nodes (7): clean_pr_result(), _config(), _ida_conditions(), _ida_ms(), noisy_pr_result(), _replaced(), TestReplicateExclusion

### Community 116 - "Simulation View"
Cohesion: 0.09
Nodes (3): session_model(), test_a_copy_of_a_session_carries_its_simulation_settings(), window()

### Community 117 - "Simulation Plots and Overlay"
Cohesion: 0.14
Nodes (4): Knob, _three_figures(), unit_text(), _KnobRow

### Community 119 - "Update Check Lifecycle Tests"
Cohesion: 0.09
Nodes (14): test_replicates_the_fit_left_out_are_named_with_what_the_intervals_rest_on(), per_replica_result(), _read(), _shown(), test_a_column_of_own_fits_shares_a_power_of_ten_only_where_every_value_reads_as_itself(), test_a_line_with_no_figure_says_nothing_on_hover_about_figures(), test_a_replicate_fit_that_ran_to_a_bound_is_counted_and_not_summarised(), test_a_replicate_p_value_near_one_reads_as_the_bound_every_report_writes() (+6 more)

### Community 120 - "Fit Cancellation Test Stubs"
Cohesion: 0.11
Nodes (11): _deliver_new_fit(), _demo(), fits(), _holding(), _inconsistencies(), second(), _signals(), test_an_edit_is_said_once() (+3 more)

### Community 121 - "Sensitivity Export Fixtures"
Cohesion: 0.11
Nodes (13): build_artefacts(), _write_raw_csv(), _write_raw_txt(), _write_results_csv(), _write_results_json(), _write_results_txt(), _artefact(), test_a_budget_with_no_number_in_it_is_refused_rather_than_written_empty() (+5 more)

### Community 122 - "Session Model Rule Tests"
Cohesion: 0.12
Nodes (10): checks(), dialogs(), _ScriptedCheck, _settle(), _SlowToEnd, test_a_check_that_reported_is_deleted_only_once_its_thread_has_ended(), test_a_finished_check_lets_go_of_itself_and_not_of_the_check_that_replaced_it(), test_asking_for_a_check_while_one_is_running_says_so() (+2 more)

### Community 123 - "Uncertainty Budget Validation"
Cohesion: 0.09
Nodes (5): concentration_problem(), at(), _molar_text(), _no_measurements(), _whose()

### Community 124 - "Replicate Outlier Detection"
Cohesion: 0.13
Nodes (3): ZScoreReplicaFilter, _ms_with_outlier(), TestZScoreReplicaFilter

### Community 125 - "Update Check and Download"
Cohesion: 0.15
Nodes (15): _data(), _holding(), _state(), test_a_cancelled_fit_leaves_the_previous_result_as_it_was(), test_a_condition_hides_the_fit_once_its_edit_is_finished_and_setting_it_back_shows_it_again(), test_a_fit_that_cannot_start_says_why(), test_a_fit_that_needs_a_refit_is_marked_out_of_date_everywhere(), test_adding_files_to_a_session_with_no_data_keeps_the_results_it_holds() (+7 more)

### Community 126 - "Download Worker Dialog"
Cohesion: 0.12
Nodes (4): diamond(), LegendRow, paint_symbol(), spaced_ticks()

### Community 127 - "Session Copy and Cancellation"
Cohesion: 0.13
Nodes (4): is_newer(), newest_release(), test_a_beta_build_is_offered_the_newest_published_release_beta_or_stable(), TestIsNewer

### Community 128 - "Unit Display Formatting"
Cohesion: 0.10
Nodes (4): DownloadWorker, _os_label(), _pick_asset(), UpdateAvailableDialog

### Community 130 - "Validation Check Rows"
Cohesion: 0.13
Nodes (8): test_a_failed_run_says_why_and_keeps_the_last_result_shown(), test_a_run_counts_its_fits_on_the_status_bar_and_estimates_the_time_left(), test_a_run_uses_the_bounds_and_the_settings_stated(), capture(), test_a_seed_typed_and_run_at_once_is_the_seed_the_run_uses(), test_a_stopping_run_says_so_on_the_status_bar_and_not_its_counts(), test_new_data_discards_a_run_still_going(), _wait_for_worker()

### Community 131 - "Reference F-Test Profiles"
Cohesion: 0.12
Nodes (9): check_for_updates(), get_bool(), set_bool(), store(), _isolated_settings(), test_get_bool_returns_default_when_unset(), test_set_and_get_bool_round_trip(), test_string_backed_values_are_coerced() (+1 more)

### Community 133 - "Session Data and Replicates"
Cohesion: 0.16
Nodes (8): test_a_row_of_another_code_is_not_read_but_is_not_lost(), test_pruning_drops_only_the_rows_of_another_code(), test_pruning_repairs_a_damaged_file(), load(), path(), prune(), _readable(), row_key()

### Community 134 - "Titration Data and Plot Axes"
Cohesion: 0.21
Nodes (4): GDAAssay, TestGDAQuantityConditions, _gda(), TestGDAFailFast

### Community 136 - "Session Data Edits and Clearing"
Cohesion: 0.17
Nodes (11): Place, _cue(), _fitted(), _same(), test_fit_results_and_plot_appearance_draw_one_plot_whatever_the_replicate_display(), test_measurements_draws_the_same_points_raw_with_no_curve(), test_measurements_names_the_fitted_value_and_opens_fit_results(), test_the_cue_is_gone_while_a_fit_runs() (+3 more)

### Community 137 - "Session Closing Tests"
Cohesion: 0.13
Nodes (5): SourceEntry, _source(), test_an_input_that_cannot_vary_is_not_counted_as_varying(), test_each_source_is_told_its_own_fault_and_every_fault_is_named_at_once(), test_the_form_states_the_whole_error_model()

### Community 138 - "Main Window Tests"
Cohesion: 0.12
Nodes (7): code_copy(), results(), test_a_field_named_as_ignored_does_not_decide_the_exit_status(), test_another_numpy_or_scipy_retires_the_rows(), test_the_hash_covers_every_package_a_fit_goes_through(), test_the_whole_engine_package_is_hashed_and_not_only_the_fit_path(), _compare()

### Community 140 - "Fit Worker Cleanup Tests"
Cohesion: 0.13
Nodes (18): Eight paper claims, Five tolerances with scientific meaning, What stays unchanged, BI-1 Bit-for-bit equality (path with nothing stated), CI-12 Interval on noise-free data, Claims of the paper and their support, Core property catalogue (properties.md), FT-2 Global minimum is found (+10 more)

### Community 142 - "Shared Error Sources"
Cohesion: 0.18
Nodes (5): main(), _evaluate(), test_a_job_that_fails_outright_stops_the_batch_at_once_in_plain_words(), test_a_stop_is_answered_while_the_pool_is_still_starting(), test_a_stopped_batch_drops_the_fits_it_had_queued()

### Community 143 - "Budget Validation Cases"
Cohesion: 0.13
Nodes (17): Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save), Pint units audit, au = [signal] dimension fix, core/units.py (reference), core/pipeline/fit_pipeline.py (reference), core/optimizer/scaling.py _scale_factor (reference), test_registry_units.py (reference), Pint practical reference (+9 more)

### Community 144 - "Conditional Fit Results Tests"
Cohesion: 0.26
Nodes (12): X(), _free_fixed_exactly(), _sig(), _sp(), test_dba_species_close_mass_balance_and_rebuild_signal(), test_dba_species_hold_their_digits_where_the_fixed_species_is_all_but_used_up(), test_dye_alone_species_is_the_titrant(), test_gda_species_close_mass_balance_and_rebuild_signal() (+4 more)

### Community 145 - "Datasets and Design System"
Cohesion: 0.16
Nodes (7): _contrast(), fusion(), _luminance(), restore_mode(), test_a_message_box_icon_stands_out_from_the_box_in_either_mode(), test_a_message_box_reads_in_either_mode(), test_the_mode_chosen_is_the_scheme_qt_draws_in_against_the_operating_system()

### Community 146 - "Parameter Kinds and Binding Constants"
Cohesion: 0.14
Nodes (6): ParamKind, test_binding_constants_are_exactly_the_log_scale_params(), test_every_parameter_has_a_kind(), test_every_signal_coefficient_of_a_binding_assay_names_a_species_the_assay_returns(), test_param_kind_matches_declared_unit(), test_signal_unit_has_its_own_dimension()

### Community 147 - "Results Export and Import"
Cohesion: 0.16
Nodes (5): plain_label(), _subscript(), test_every_parameter_and_input_is_named_from_one_label_in_every_view(), test_plain_label_gives_back_the_characters_html_escaped(), TestPlainLabel

### Community 149 - "Species Readout Widget"
Cohesion: 0.17
Nodes (7): JointRegion, region(), test_a_cell_is_judged_against_its_own_cut_off(), test_a_cell_the_model_could_not_be_solved_in_is_outside_the_region(), test_a_pair_is_read_off_the_surface_the_region_is_drawn_from(), test_a_pair_outside_the_region_s_box_is_outside_the_region(), region_excess()

### Community 150 - "Documentation Currency Tests"
Cohesion: 0.13
Nodes (15): DBA host-to-dye titration data, Dye-alone calibration data, GDA titration data, IDA titration data, Data meta data readme, Dye-alone linear fit results, SupraSimFit design system, One meaning per colour principle (+7 more)

### Community 151 - "Input-Aware Documentation Tests"
Cohesion: 0.17
Nodes (4): SensitivityWorker, test_worker_delivers_a_held_back_count_as_soon_as_a_cancel_is_seen(), run(), test_worker_throttles_progress_but_never_drops_the_last_count()

### Community 152 - "Input-Aware Validation Grid"
Cohesion: 0.18
Nodes (4): test_the_command_renders_every_reference_screen_in_both_themes(), archive(), previous_release(), row()

### Community 154 - "Titration Plot Widget"
Cohesion: 0.15
Nodes (6): test_a_change_in_how_a_row_is_generated_or_scored_retires_the_rows(), test_changing_what_the_code_does_retires_the_rows(), test_rewording_a_docstring_keeps_the_rows(), code_hash(), _files(), _without_docstrings()

### Community 156 - "Per-Replicate Fit Recovery"
Cohesion: 0.23
Nodes (5): fit_view(), TestFitViewAtMovedInputs, signal(), result_off_by(), solve()

### Community 158 - "Word-Breaking Label"
Cohesion: 0.18
Nodes (3): side(), _SidePanel, _View

### Community 160 - "Result Mismatch Notes"
Cohesion: 0.14
Nodes (6): _live_texts(), test_no_live_text_names_machinery_the_app_does_not_have(), test_the_architecture_table_names_every_pipeline_module(), test_the_documents_name_the_fit_the_app_performs(), test_the_scan_reaches_the_texts_a_reader_and_the_program_depend_on(), test_the_validation_readme_lists_every_check_with_its_claim_and_criterion()

### Community 161 - "Conditions Form Layout"
Cohesion: 0.14
Nodes (7): test_a_field_one_run_writes_and_the_other_does_not_is_a_difference(), test_a_field_that_moved_is_named_with_its_case_and_seed(), test_a_quantity_neither_run_could_produce_is_not_a_difference(), test_the_code_and_the_wall_times_are_not_compared(), test_two_runs_of_the_same_code_differ_in_nothing(), differences(), _same()

### Community 164 - "Stepwise Mass Balance Tests"
Cohesion: 0.15
Nodes (7): _renamed(), _table_rows(), test_reports_of_an_imported_fit_name_its_replicates_as_fit_details_does(), test_txt_report_lists_every_replicate_with_its_own_fit_and_its_verdict(), test_txt_report_stars_the_parameters_the_data_fix_only_together(), test_txt_report_tables_what_was_stated_and_where_the_fit_put_each_input(), test_txt_report_writes_an_uncertainty_in_the_input_s_own_unit_the_way_it_writes_a_concentration()

### Community 165 - "Simulated Truth Conditions"
Cohesion: 0.20
Nodes (6): FitCancelled, slow_fit(), fake(), fitted(), watchful_fit(), run()

### Community 167 - "Sensitivity Panel Tests"
Cohesion: 0.18
Nodes (4): icon(), pixmap(), svg(), test_every_icon_is_valid_svg()

### Community 169 - "Replicate Statistics Round Trip"
Cohesion: 0.18
Nodes (3): fmt_interval_html(), _interval_text(), TestFmtInterval

### Community 170 - "Interval Widening Reasons"
Cohesion: 0.20
Nodes (4): FitWorker, test_a_worker_failure_names_the_step_and_the_log(), test_a_fit_the_pipeline_refuses_is_reported_in_its_own_words(), raising()

### Community 171 - "Parameter Bound Entry"
Cohesion: 0.17
Nodes (7): run(), made_on(), _deliver_sensitivity(), test_a_bound_that_cannot_be_read_hides_the_fit(), test_a_sensitivity_run_is_hidden_by_a_bound_or_the_replicate_mode_its_baseline_was_not_fitted_under(), test_changing_an_uncertainty_hides_the_sensitivity_run_it_was_drawn_from(), _type_bound()

### Community 172 - "Sidebar and Status Bar"
Cohesion: 0.17
Nodes (7): _law(), test_csv_carries_the_design_effect_of_each_interval_and_one_where_nothing_widened_it(), test_csv_carries_the_noise_law_on_every_row_of_the_fit(), test_txt_report_puts_the_noise_law_under_the_r2_of_the_fit_quality_block(), test_txt_report_says_an_uncertain_noise_law_widened_the_interval_and_says_nothing_where_nothing_did(), test_txt_report_says_what_widened_the_interval_and_by_what_factor(), _widened()

### Community 173 - "Bound Estimate Formatting"
Cohesion: 0.18
Nodes (11): Test-suite pass: brief, Defect found on the way policy, GUI wording requirements, Runtime minimised, never capped, R5 serial timing run, test_the_command_renders_every_reference_screen_in_both_themes, Test-suite pass: status, Coordinator role (+3 more)

### Community 175 - "Side Panel Label Width"
Cohesion: 0.25
Nodes (3): _Accepter, _Fallback, _Rejecter

### Community 176 - "Session Settings"
Cohesion: 0.18
Nodes (3): TestH2GMassBalance, TestHG2MassBalance, equations()

### Community 177 - "Plot Export Components"
Cohesion: 0.18
Nodes (6): one_pool(), test_a_half_written_line_costs_its_own_row_and_no_other(), test_a_key_only_one_run_holds_is_not_compared(), test_a_resumed_run_computes_only_the_missing_rows(), test_rows_come_back_as_they_went_in(), append()

### Community 178 - "Stepwise Assay Registration"
Cohesion: 0.29
Nodes (4): pytest_collection_finish(), pytest_runtest_protocol(), _subclasses(), _traced()

### Community 179 - "DBA Forward Model Tests"
Cohesion: 0.20
Nodes (5): _evaluate_batch(), _init_worker(), _thread_capped_children(), test_a_worker_started_under_the_cap_inherits_it(), test_the_thread_cap_is_lifted_from_this_process_again()

### Community 181 - "Project Docs and References"
Cohesion: 0.22
Nodes (6): dialogs(), record(), watchful_fit(), run(), watchful_sensitivity(), run()

### Community 183 - "Replicate Fit Quality Scores"
Cohesion: 0.20
Nodes (5): facts(), test_a_closed_interval_that_misses_the_truth_is_counted_over_every_fit(), test_a_closed_lower_edge_of_the_second_constant_above_the_truth_is_counted_whatever_the_upper_side_does(), test_the_coverage_of_a_weighted_fit_is_split_by_how_far_its_weights_spread(), test_the_one_step_null_judges_a_second_constant_closed_below()

### Community 185 - "Root Solver Robustness"
Cohesion: 0.28
Nodes (3): _canonical_unit(), fmt_unit_html(), TestFmtUnitHtml

### Community 186 - "Forward Model Equilibrium Checks"
Cohesion: 0.33
Nodes (4): _heatmap(), _ida_ms(), test_a_run_is_not_refused_because_the_interval_of_a_fit_would_be(), test_the_run_starts_from_the_fit_at_the_inputs_as_entered()

### Community 187 - "Data Fingerprint and Refusals"
Cohesion: 0.25
Nodes (5): figure_head(), PlotHeader, PlotNavigation, Plots (Design §7), Saved figure

### Community 188 - "Profile Interval Literature"
Cohesion: 0.29
Nodes (4): import_results(), _read_results_file(), test_a_results_file_carries_what_widened_the_interval_back_into_the_report(), test_the_report_of_an_imported_result_says_what_the_fit_said()

### Community 192 - "R² Formatting"
Cohesion: 0.29
Nodes (7): SupraSimFit Readme, data/Readme.md (reference), docs/scientific-summary.md (reference), Sinn et al. 2019 CB8 indicator-displacement assay, Sinn et al. 2020 guest-displacement assay, SupraSimFit desktop app, validation/README.md (reference)

### Community 197 - "Stepwise Reference Solve"
Cohesion: 0.40
Nodes (3): SensitivityRunError, test_worker_reports_an_unexpected_failure_in_plain_words(), written()

### Community 198 - "Dialog Recording Fixtures"
Cohesion: 0.33
Nodes (6): Bates & Watts 1988, F-test profile interval, Hodges & Sargent 2001, Input-aware penalised profile interval, Raue et al. 2009, Signal coefficient degeneracy

### Community 202 - "Validation Seed Ladder"
Cohesion: 0.33
Nodes (3): facts(), test_a_weighted_fit_reports_the_law_it_was_weighted_by(), test_the_reported_interval_is_judged_and_its_cost_reported_beside_it()

### Community 206 - "GUI Command Actions"
Cohesion: 0.40
Nodes (5): Validation README, fit_measurement_set, Seed ladder 100→200→400, validation.criteria.ladder_operating_characteristic, Result store (code-hashed jsonl)

### Community 207 - "Error Source Statements"
Cohesion: 0.50
Nodes (4): Dilution of fixed totals, Scaling identity of elasticities, Sobol' 2001, Sobol' variance decomposition

### Community 208 - "Simulation Measurement Set"
Cohesion: 0.50
Nodes (4): ASDSE/SupraSimFit#66, NL-5 Share recovers noise shape (rate), E. The noise law (NL-1–NL-8), I. Model checking (DG-1–DG-8)

### Community 209 - "Parameter Name Formatting"
Cohesion: 0.50
Nodes (4): A. Equilibrium models (EQ-1–EQ-16), B. Assays, signal model, dilution (SG-1–SG-11), H. Errors of titrant additions (AD-1–AD-6), Appendix: Wolfram derivations W1–W6

### Community 218 - "Diagnostic P-Values"
Cohesion: 0.67
Nodes (3): Input conflict statistic, Lack-of-fit F test and runs test, Holm-combined verdict

### Community 219 - "Slider Value Setting"
Cohesion: 0.67
Nodes (3): Hadi & Simonoff 1993, Replicate forward search and Cochran test, Replicates averaged, not pooled

### Community 220 - "Session Views Package"
Cohesion: 0.67
Nodes (3): Four tests failing on base f4658958, core.pipeline.sensitivity._fit_perturbed, test_the_point_weights_of_the_run_reach_every_worker_process

## Ambiguous Edges - Review These
- `Variable projection fit` → `Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save)`  [AMBIGUOUS]
  docs/fitting_workflow.jpg · relation: conceptually_related_to

## Knowledge Gaps
- **79 isolated node(s):** `uv`, `fitting-app`, `Bradley, Robustness? (1978)`, `Buehler, Some validity criteria for statistical inferences (1959)`, `SimulationForm` (+74 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3966 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **86 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AssayType` connect `Linearised Projected Fits` to `Error Model Sources`, `Assay Module Definitions`, `Reference Screen Rendering`, `Fit Diagnostics Statistics`, `Theme and Figure Painting`, `Titration Data and Plot Axes`, `Input-Aware Fitting`, `Session Data Edits and Clearing`, `Export Multiple Dialog`, `Results CSV Export`, `Input Uncertainty Specs`, `Hidden Fits Tests`, `Menu and Popover Painting`, `Variance Budget Computation`, `Fit Result Container`, `Joint Confidence Region`, `Parameter Kinds and Binding Constants`, `Results Export and Import`, `Painted Text and Axes`, `Noise Law Model`, `Profile Likelihood Fitting`, `Measurement Set Container`, `Card and Label Widgets`, `Budget and Analysis Form`, `Data Preprocessing Pipeline`, `Plot Appearance Settings`, `Parameter Summary Formatting`, `DBA Assay Model`, `Base Assay Class`, `User-Facing Labels`, `Validation Store Tests`, `Path Problem Geometry`, `Dataset Loading`, `Shared and Addition Errors`, `Session Editing and Status`, `Confidence View`, `GUI Layout Tests`, `Validation Scenario Grids`, `Reference Interval Validation`, `Conflict Verdict Sentences`, `Sobol Sensitivity Indices`, `Interval Inflation Factor`, `Session Model State`, `Binding View`, `EnSight File Reader`, `Jasco File Reader`, `Reader Registry Protocol`, `Plot Appearance Tests`, `Misfit and Conflict Tests`, `Build and Release Workflow`, `Uncertainty View Tests`, `Fit View Reproduction`, `Plot Zoom Navigation`, `Imported Result Verification`, `Results File Provenance Checks`, `Session Model Consistency Tests`, `Multi-File Replicate Loading`, `GUI Layout Rule Checks`, `Fit Cancellation Test Stubs`, `Sensitivity Export Fixtures`, `Update Check and Download`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 200 inferred relationships involving `AssayType` (e.g. with `BaseAssay` and `DBAAssay`) actually correct?**
  _`AssayType` has 200 INFERRED edges - model-reasoned connections that need verification._
- **What connects `uv`, `fitting-app`, `Bradley, Robustness? (1978)` to the rest of the system?**
  _79 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Error Model Sources` be split into smaller, more focused modules?**
  _Cohesion score 0.020123800215522642 - nodes in this community are weakly interconnected._
- **Why does `SessionModel` connect `Binding View` to `Error Model Sources`, `Assay Module Definitions`, `Analysis Configuration and Simulation`, `Fit Diagnostics Statistics`, `Dropdown Widget`, `Linearised Projected Fits`, `Input-Aware Fitting`, `Theme and Figure Painting`, `Session Data Edits and Clearing`, `Button and Checkbox Widgets`, `Hidden Fits Tests`, `Joint Confidence Region`, `Profile Likelihood Fitting`, `Input-Aware Documentation Tests`, `Budget and Analysis Form`, `Data Preprocessing Pipeline`, `DBA Assay Model`, `Fit Config Serialization`, `Error Model Entry Form`, `Base Assay Class`, `Confidence Verdict Rejections`, `Interval Widening Reasons`, `Ka Grid Intervals`, `Measurement Set Tests`, `Validation Scenario Grids`, `Validation Run Jobs`, `Sensitivity View Blocks`, `Saved Figure Tests`, `Measurements View`, `Graph CI Workflow`, `Session Export Actions`, `Replica Signal Access`, `Z-Score Replica Filter`, `Fit View Reproduction`, `Plot Zoom Navigation`, `Per-Replicate Fit Tests`, `Session Model Consistency Tests`, `Multi-File Replicate Loading`, `GUI Layout Rule Checks`, `Simulation View`, `Fit Cancellation Test Stubs`, `Update Check and Download`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Are the 34 inferred relationships involving `ErrorModel` (e.g. with `FitConfig` and `reports_conditional()`) actually correct?**
  _`ErrorModel` has 34 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Variable projection fit` and `Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._