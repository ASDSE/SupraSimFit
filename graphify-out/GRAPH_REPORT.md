# Graph Report - SupraSimFit  (2026-12-07)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 9524 nodes · 26187 edges · 247 communities (156 shown, 91 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 2524 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `bd80c887`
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
- Replicate Outlier Detection
- Update Check and Download
- Download Worker Dialog
- Session Copy and Cancellation
- Unit Display Formatting
- Analysis Configuration and Simulation
- Validation Check Rows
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
- On-Bound Estimate Display
- R² Formatting
- Competitive Binding Model Tests
- Replicate Noise Variance
- Titration Legend Redraw
- Replicate Spread Columns
- Stepwise Reference Solve
- Dialog Recording Fixtures
- Stepwise Release Precision
- Solver Speciation Robustness Tests
- Validation Seed Ladder
- Binding Constant Profiles
- Sobol Sensitivity Analysis
- Simulated Data Export
- GUI Command Actions
- Error Source Statements
- Simulation Measurement Set
- Input Error Quantiles
- Misfit and Conflict Tests
- Replicate Outlier Detection
- Second Constant Pretest
- Plot Labels and Export
- Diagnostic P-Values
- Slider Value Setting
- Binding Constant Spread
- Error Budget Spread
- Unit Tests Package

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
- `test_a_duplicate_session_takes_the_appearance_of_the_one_it_copies()` --uses--> `Change`  [INFERRED]
  tests/unit/gui/test_plot_appearance.py → gui/session_model.py
- `test_setting_an_appearance_says_so_once_and_setting_it_again_says_nothing()` --uses--> `Change`  [INFERRED]
  tests/unit/gui/test_plot_appearance.py → gui/session_model.py
- `test_the_settings_show_what_the_mode_needs_and_lock_during_a_run()` --uses--> `SensitivityMode`  [INFERRED]
  tests/unit/gui/test_sensitivity_view.py → core/pipeline/sensitivity.py
- `Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save)` --conceptually_related_to--> `Variable projection fit`  [AMBIGUOUS]
  docs/fitting_workflow.jpg → docs/scientific-summary.md
- `_coefficient_box()` --uses--> `Projection`  [INFERRED]
  tests/unit/test_input_aware.py → core/pipeline/varpro.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Ka confidence interval construction** — docs_scientific_summary_f_test_interval, docs_scientific_summary_design_effect, docs_scientific_summary_input_aware_interval, docs_scientific_summary_one_step_pretest, docs_scientific_summary_noise_law [EXTRACTED 0.85]
- **How a validation rate is judged** — validation_readme_bradley_criterion, validation_readme_clopper_pearson, validation_readme_ladder, validation_readme_operating_characteristic, validation_readme_ladder_operating_characteristic [EXTRACTED 0.85]
- **Rates no validation check claims, deferred to issues** — docs_testing_properties_sm_6, docs_testing_properties_nl_5, docs_testing_properties_issue65, docs_testing_properties_issue66 [EXTRACTED 0.90]
- **Saved figure export pipeline** — docs_design_design_saved_figure, docs_design_design_export_stacked, docs_design_design_export_widget, docs_design_design_figure_head [EXTRACTED 0.90]
- **Model checking verdict combining misfit and conflict tests** — docs_scientific_summary_verdict, docs_scientific_summary_lack_of_fit, docs_scientific_summary_conflict_statistic, docs_scientific_summary_input_aware_interval [EXTRACTED 0.90]
- **Property sections supporting the paper's eight claims** — docs_testing_properties_claim_mapping, docs_testing_properties_section_d_fit, docs_testing_properties_section_e_noise_law, docs_testing_properties_section_f_intervals, docs_testing_properties_section_g_input_aware, docs_testing_properties_section_h_additions, docs_testing_properties_section_j_sensitivity, docs_testing_properties_section_k_simulation [EXTRACTED 0.90]
- **Governing documents of the test-suite pass** — docs_testing_brief_test_suite_pass_brief, docs_testing_status_test_suite_pass_status, docs_testing_properties_core_property_catalogue [EXTRACTED 0.90]
- **Example assay datasets** — data_dba_system_host_to_dye, data_gda_system, data_ida_system, data_dye_alone [INFERRED 0.80]
- **Checks fit through the interface's own calls** — validation_readme_fit_measurement_set, validation_readme_fit_measurement_set_per_replica, validation_readme_fit_profile [INFERRED 0.80]

## Communities (247 total, 91 thin omitted)

### Community 0 - "Error Model Sources"
Cohesion: 0.02
Nodes (110): _point_weights(), _fixed_inputs(), cut(), reported(), result(), FittedParameters, _ka_grid(), ProjectedFit (+102 more)

### Community 1 - "Assay Module Definitions"
Cohesion: 0.02
Nodes (135): InputShift, ProfileResult, KaInterval, _bump_profile(), _conflicted(), _crossings(), _pixel(), stepped() (+127 more)

### Community 2 - "Reference Screen Rendering"
Cohesion: 0.02
Nodes (66): _again_on_display(), main(), _pointer(), render_all(), render_screen(), Screen, file_filter(), appearance() (+58 more)

### Community 3 - "Fit Diagnostics Statistics"
Cohesion: 0.02
Nodes (53): AxisScale, badge(), Button, Callout, canvas_section(), card_edge(), card_fill(), _card_rule() (+45 more)

### Community 4 - "Theme and Figure Painting"
Cohesion: 0.03
Nodes (50): BaseAssay, create_dba_host_to_dye(), H2GAssay, HG2Assay, AssayMetadata, AssayType, get_metadata(), list_assay_types() (+42 more)

### Community 5 - "Linearised Projected Fits"
Cohesion: 0.03
Nodes (92): ErrorModel, estimated_fit_count(), estimated_model_solves(), SensitivityConfig, SensitivityMode, test_the_cost_of_a_sample_size_is_the_fit_count_of_the_run(), _assert_identical(), _cost_config() (+84 more)

### Community 6 - "Input-Aware Fitting"
Cohesion: 0.02
Nodes (70): fit_measurement_set(), FitConfig, SessionSettings, aware(), TestDemoQualityOnFittedReplicates, TestDataWithoutScatter, TestFitMeasurementSet, TestWeakBinding (+62 more)

### Community 7 - "IDA Assay Fitting Pipeline"
Cohesion: 0.03
Nodes (99): ida_species(), _addition_loading(), _aware_params(), _diagnose(), _finite_or_none(), _fit_weighted(), _misfit(), _record_data() (+91 more)

### Community 8 - "Export Multiple Dialog"
Cohesion: 0.02
Nodes (77): budget_of(), BudgetRow, _density_ratio(), elasticities(), elasticity_perturbations(), homogeneity_sum(), homogeneity_tolerance(), identity_applies() (+69 more)

### Community 9 - "Input Uncertainty Specs"
Cohesion: 0.02
Nodes (51): IDAAssay, fit_assay(), fit_measurement_set_per_replica(), fit_replica_ids(), assert_within_tolerance(), _make_ida_data(), clean_pr_result(), _config() (+43 more)

### Community 10 - "Results CSV Export"
Cohesion: 0.04
Nodes (85): export_results_csv(), diagnostic_cells(), ends(), number(), _csv_rows(), _diluted_shared_result(), _input_aware_result(), _law() (+77 more)

### Community 11 - "Sensitivity Result Formatting"
Cohesion: 0.02
Nodes (26): _common_fields(), ConditionalFit, _config_to_dict(), offsets_held_at_zero(), summarize_parameters(), badge(), TestReplicateColumns, test_an_imported_fit_names_its_replicates_by_their_letters_without_the_data() (+18 more)

### Community 12 - "Button and Checkbox Widgets"
Cohesion: 0.03
Nodes (24): diamond(), Field, _focus_ring(), LegendRow, _menu_command(), menu_html(), _menu_separator(), MenuRow (+16 more)

### Community 13 - "Hidden Fits Tests"
Cohesion: 0.03
Nodes (60): _flatness(), noise_law(), NoiseBasis, NoiseLaw, _read_share(), objective(), replicate_scatter(), _scatter() (+52 more)

### Community 14 - "Menu and Popover Painting"
Cohesion: 0.03
Nodes (75): InputSpec, SpecKind, specs_from_dict(), specs_to_dict(), restate(), spread_pct(), ranged_result(), TestStatedUncertainty (+67 more)

### Community 15 - "Variance Budget Computation"
Cohesion: 0.03
Nodes (70): addition_loading(), perturb_titrant(), _require_rising(), test_the_readout_reads_the_profile_between_the_drawn_points(), test_a_source_common_to_every_concentration_widens_the_interval_by_its_own_sigma(), edge(), penalised(), test_a_split_interval_draws_its_stretches_under_a_cut_off_that_steps() (+62 more)

### Community 16 - "Fit Result Container"
Cohesion: 0.03
Nodes (71): is_shared(), SensitivityResult, _assay(), _axis_value(), badge(), budget_csv_rows(), budget_refusal(), budget_table() (+63 more)

### Community 17 - "Joint Confidence Region"
Cohesion: 0.03
Nodes (24): MenuColumns, space(), _Toolbar, BarChip, _clear(), _extent(), heat_map(), HeatBar (+16 more)

### Community 18 - "Ka Profile Intervals"
Cohesion: 0.03
Nodes (45): competitive_signal_point(), dba_signal(), gda_signal(), ida_signal(), linear_signal(), build_concentration_vector(), simulate_dataset(), dba_clean() (+37 more)

### Community 19 - "Painted Text and Axes"
Cohesion: 0.03
Nodes (45): menu(), PlotAppearance, plot_appearance_default(), reset_plot_appearance_default(), reset_unreadable(), set_plot_appearance_default(), _stored_plot_appearance(), import_appearance() (+37 more)

### Community 20 - "Noise Law Model"
Cohesion: 0.03
Nodes (52): test_a_titration_without_addition_error_is_drawn_from_its_noise_stream_alone(), test_what_is_drawn_keys_the_measurement_and_what_is_stated_keys_the_case(), test_what_the_fit_is_told_leaves_the_measurement_alone(), test_a_budget_case_is_addressed_by_what_it_runs(), test_every_exact_case_carries_the_source_its_claim_is_about(), dba_complex(), dba_signal_at(), fingerprint() (+44 more)

### Community 21 - "Simulation Settings"
Cohesion: 0.04
Nodes (66): status_messages(), _assert_back(), _assert_hidden(), _curves(), _data(), _deliver(), _deliver_sensitivity(), _diluted_session() (+58 more)

### Community 22 - "Profile Likelihood Fitting"
Cohesion: 0.03
Nodes (51): rejections(), input_name(), reports_conditional(), _axis(), _count(), failed_sentence(), headers(), _inputs_tested() (+43 more)

### Community 23 - "Measurement Set Container"
Cohesion: 0.03
Nodes (48): test_a_run_takes_the_cases_whose_id_one_expression_matches(), facts(), test_a_closed_interval_that_misses_the_truth_is_counted_over_every_fit(), test_a_closed_lower_edge_of_the_second_constant_above_the_truth_is_counted_whatever_the_upper_side_does(), test_a_verdict_that_blames_the_model_the_inputs_or_both_is_a_false_alarm_on_good_data(), test_the_coverage_of_a_weighted_fit_is_split_by_how_far_its_weights_spread(), test_the_one_step_null_judges_a_second_constant_closed_below(), test_the_replicate_metrics_count_a_fit_that_lost_a_clean_replicate_once() (+40 more)

### Community 24 - "Card and Label Widgets"
Cohesion: 0.03
Nodes (31): load_measurements(), load_measurements_multi(), test_import_of_a_file_written_before_the_arithmetic_marker_is_shown_as_stored(), test_import_of_a_released_per_replicate_file_says_why_its_numbers_changed(), TestDispatch, TestBMGRoundTripAfterConcentrationFix, TestMeasurementWriters, _jasco() (+23 more)

### Community 25 - "Budget and Analysis Form"
Cohesion: 0.04
Nodes (44): FitResult, _at_bound(), _binding_constant_keys(), input_replica_ids(), _ka_boxes(), parameters_on_bound(), ParameterSummary, replica_order() (+36 more)

### Community 26 - "Validation Table Tests"
Cohesion: 0.03
Nodes (24): FittingSession, side(), _SidePanel, _View, session(), session(), session(), test_opening_plot_appearance_reads_what_another_session_stored() (+16 more)

### Community 27 - "Data Preprocessing Pipeline"
Cohesion: 0.03
Nodes (9): CompactIntervals, ConcentrationGrid, FileCard, NavItem, ReadoutCard, SectionHeader, Segmented, commit() (+1 more)

### Community 28 - "Plot Appearance Settings"
Cohesion: 0.04
Nodes (46): addition_noise_covariance(), AdditionDraws, _bootstrap_ratios(), conflict_added(), conflict_p_value(), conflict_reference(), conflict_test(), _count_runs() (+38 more)

### Community 29 - "Parameter Summary Formatting"
Cohesion: 0.04
Nodes (49): fake_run(), state_dilution(), _deliver_sensitivity(), _load(), _session(), _settle(), _start(), _state_an_uncertainty() (+41 more)

### Community 30 - "DBA Assay Model"
Cohesion: 0.05
Nodes (17): MeasurementReader, ResultWriter, _header_comment(), _iter_points(), write_measurements_csv(), write_measurements_txt(), save_results(), get_reader() (+9 more)

### Community 31 - "Dye-Alone Calibration Assay"
Cohesion: 0.03
Nodes (35): Budget, AnalysisForm, _plain(), test_a_fixed_seed_must_be_a_whole_number_the_analysis_accepts(), test_a_new_run_going_is_said_only_where_run_state_shows(), test_a_run_stopped_during_its_elasticity_refits_shows_no_nan_and_says_only_that_it_stopped(), test_a_seed_that_is_no_whole_number_in_range_is_refused_not_raised(), test_a_shared_source_and_the_additions_are_ranked_beside_the_inputs() (+27 more)

### Community 32 - "Error Model Entry Form"
Cohesion: 0.04
Nodes (6): _edit(), edit(), _format_remaining(), _release(), retire(), test_a_copy_of_a_session_carries_its_simulation_settings()

### Community 33 - "Base Assay Class"
Cohesion: 0.04
Nodes (23): DyeAloneAssay, GDAAssay, bounds_from_dye_alone(), fit_linear_assay(), X(), _dye_alone_assay(), TestChainedWorkflow, TestDyeAloneEndToEnd (+15 more)

### Community 34 - "User-Facing Labels"
Cohesion: 0.04
Nodes (31): format_channel_label(), bundled(), Dataset, _format_of(), _from_file(), _make_ms(), readable_extensions(), _slice_channel() (+23 more)

### Community 35 - "Validation Coverage Checks"
Cohesion: 0.04
Nodes (48): PaintedText, assert_card_fits(), move_pointer(), _show(), test_a_fit_with_no_binding_constant_says_there_is_nothing_to_profile(), test_a_fit_with_no_profile_and_no_data_asks_for_the_data_before_the_fit(), test_a_profile_that_failed_says_why_in_plain_words_beside_the_readings(), test_each_plot_header_sits_closer_to_its_own_plot_than_to_the_one_above() (+40 more)

### Community 36 - "Fit Diagnostics Serialization"
Cohesion: 0.05
Nodes (15): MeasurementSet, apply_preprocessing(), get_step(), PreprocessingStep, register_step(), ZScoreReplicaFilter, _perturbed_ms(), ProfileWorker (+7 more)

### Community 37 - "Ensemble Statistics and Metrics"
Cohesion: 0.05
Nodes (17): density(), _on_one_path(), _one_step_p(), _Point, _Problem, held(), held(), stacked() (+9 more)

### Community 38 - "Validation Store Tests"
Cohesion: 0.06
Nodes (38): _replicate_additions(), addition_signal_loading(), _basis(), _factors(), inflation(), joint_inflation(), _linearised(), paule_mandel() (+30 more)

### Community 39 - "Path Problem Geometry"
Cohesion: 0.04
Nodes (29): _all_valid(), _competitive_free_host(), _competitive_speciation(), _competitive_species_grid(), dba_species(), gda_species(), h2g_signal(), h2g_species() (+21 more)

### Community 40 - "Confidence Verdict Rejections"
Cohesion: 0.05
Nodes (7): _more_sessions(), _overlay_data(), FittingMainWindow, UpdateCheckWorker, test_load_data_offers_the_demo_and_fills_the_empty_session_on_screen(), test_the_switcher_lists_every_session_and_choosing_one_puts_it_on_screen(), test_the_startup_check_runs_only_while_switched_on()

### Community 41 - "Dark Mode Appearance"
Cohesion: 0.05
Nodes (11): Header, _clear(), ConfidenceView, gap(), gap(), _diamond_symbol(), _dotted(), _legend() (+3 more)

### Community 42 - "Dataset Loading"
Cohesion: 0.04
Nodes (32): callouts(), _display_label(), fmt_r2(), own_estimates(), callouts(), CalloutSpec, column_power(), _curve_legend() (+24 more)

### Community 43 - "Shared and Addition Errors"
Cohesion: 0.04
Nodes (10): _sample_dataframe(), _sample_measurement_set(), TestConstruction, TestDataAccess, TestFingerprint, TestImmutability, TestReplicaManagement, TestSetConcentrations (+2 more)

### Community 44 - "1:2 Host-Guest Assay"
Cohesion: 0.05
Nodes (27): Appearance, stylesheet(), sub(), _close(), contrast(), _controls(), delta_e2000(), _ink() (+19 more)

### Community 45 - "Validation Data Generation"
Cohesion: 0.08
Nodes (12): Conflict, replicate_summary(), verdict_sentence(), _diagnostics(), _f_test(), _runs(), _shift(), test_a_log10_reading_is_never_written_coarser_than_the_spread_beside_it() (+4 more)

### Community 46 - "Main Window Sessions"
Cohesion: 0.05
Nodes (26): shared_key(), SharedSource, _fitted_offsets(), default_worker_count(), _make_dba_data(), dba_with_a_common_scale(), test_own_and_shared_sources_are_reported_per_source_and_the_record_verifies(), _dba() (+18 more)

### Community 47 - "Ka Grid Intervals"
Cohesion: 0.08
Nodes (40): _settings_at_end(), test_no_tick_label_of_the_empty_titration_is_cut_at_an_edge(), test_every_link_to_the_help_raises_the_one_window_at_its_section(), test_add_files_adds_replicates_to_the_session_on_screen(), test_the_view_on_screen_is_kept_across_sessions_and_its_selection_holds(), _ancestors(), _assert_revealed(), _callout_action() (+32 more)

### Community 48 - "Measurement Set Tests"
Cohesion: 0.05
Nodes (7): concentration_unit(), SessionModel, test_before_an_analysis_sensitivity_names_only_the_steps_still_to_take(), make_model(), build(), test_a_concentration_unit_chosen_is_where_a_new_session_starts(), view()

### Community 49 - "Session Fit and Export Actions"
Cohesion: 0.05
Nodes (31): test_the_ignored_dilution_grid_fits_the_titrations_the_declared_grid_measures(), test_the_independent_reference_refuses_a_scenario_it_cannot_answer_for(), Validation README, fit_measurement_set, Seed ladder 100→200→400, validation.criteria.ladder_operating_characteristic, Result store (code-hashed jsonl), addition_aware_grid() (+23 more)

### Community 50 - "Session Editing and Status"
Cohesion: 0.06
Nodes (6): SimulationForm, test_a_stated_stock_dilutes_the_totals_the_stock_lacks_through_the_fitters_forward_model(), test_choosing_dilution_offers_a_stock_ten_times_the_highest_titrant_concentration_of_the_grid(), test_every_model_opens_on_a_curve_with_every_species_coloured(), test_the_form_takes_a_binding_models_conditions_and_stock_in_their_units(), test_the_stock_travels_to_the_new_session_and_is_refused_where_it_cannot_hold()

### Community 51 - "Confidence View"
Cohesion: 0.07
Nodes (24): test_a_field_named_as_ignored_does_not_decide_the_exit_status(), test_a_field_one_run_writes_and_the_other_does_not_is_a_difference(), test_a_field_that_moved_is_named_with_its_case_and_seed(), test_a_half_written_line_costs_its_own_row_and_no_other(), test_a_key_only_one_run_holds_is_not_compared(), test_a_quantity_neither_run_could_produce_is_not_a_difference(), test_a_resumed_run_computes_only_the_missing_rows(), test_a_row_of_another_code_is_not_read_but_is_not_lost() (+16 more)

### Community 52 - "GUI Layout Tests"
Cohesion: 0.05
Nodes (29): sobol_design(), sobol_indices_from_outputs(), sobol_indices_with_ci(), estimate_of(), quantities(), _check_against_loop(), _ishigami(), _ishigami_outputs() (+21 more)

### Community 53 - "Binding Conditions Entry"
Cohesion: 0.05
Nodes (9): projectable(), ImportCheck, _problem_list(), Refusal, _refusal_reason(), readout_value(), assay_class(), qapp() (+1 more)

### Community 54 - "Binding Help and Tests"
Cohesion: 0.06
Nodes (18): create_dba_dye_to_host(), DBAAssay, _assay(), _binary_free_host(), _competitive_free_host(), balance(), _decades_off(), _dye_signal() (+10 more)

### Community 55 - "Validation Scenario Grids"
Cohesion: 0.07
Nodes (26): FitDiagnostics, MisfitTest, Verdict, verdict(), test_the_status_bar_names_the_test_a_rejected_model_failed_and_not_the_verdict(), test_a_conflict_is_called_out_about_the_inputs_together_with_the_way_to_review_it(), test_a_hidden_fit_shows_its_note_and_nothing_else(), test_a_misfit_the_moved_inputs_explain_is_called_out_at_the_inputs_as_entered() (+18 more)

### Community 57 - "Reference Interval Validation"
Cohesion: 0.06
Nodes (20): _note(), plot_appearance_note(), _row(), SettingsWindow, worker_label(), check_for_updates(), _choice(), get_bool() (+12 more)

### Community 58 - "Validation Run Jobs"
Cohesion: 0.05
Nodes (22): dba_signal(), facts(), moved_series(), test_a_diluting_titrant_moves_the_series_and_dilutes_the_sample_by_the_volume_added(), test_a_row_of_stated_additions_carries_the_factor_each_interval_was_widened_by(), test_a_weighted_fit_reports_the_law_it_was_weighted_by(), test_an_addition_error_a_scenario_cannot_carry_is_refused(), test_each_replicate_is_measured_on_its_own_series_of_additions() (+14 more)

### Community 59 - "Conflict Verdict Sentences"
Cohesion: 0.08
Nodes (21): rows(), test_a_check_reads_only_the_cases_it_names(), test_a_family_is_pooled_over_the_seeds_every_one_of_its_cases_reached(), test_a_family_one_of_whose_cases_has_no_rows_is_not_published_as_the_family_s_rate(), test_a_filter_prints_the_matching_cases_and_says_that_it_did(), test_a_filter_that_matches_nothing_reads_no_rows_at_all(), test_a_filtered_check_that_reads_its_parent_whole_says_so_rather_than_naming_no_cases(), test_a_gap_in_a_case_s_seeds_ends_the_prefix_the_family_is_pooled_over() (+13 more)

### Community 60 - "Sobol Sensitivity Indices"
Cohesion: 0.06
Nodes (23): fmt_estimate(), fmt_sci(), fmt_value(), superscript(), times_ten(), accepted_stretches(), headline_interval(), number() (+15 more)

### Community 61 - "Interval Inflation Factor"
Cohesion: 0.05
Nodes (21): id_digest(), test_a_field_that_changes_the_data_changes_the_id(), test_a_noise_floor_says_nothing_without_noise_that_grows_with_the_signal(), test_a_scenario_refuses_a_shared_source_it_cannot_carry(), test_a_scenario_refuses_a_stock_that_says_nothing(), test_a_scenario_refuses_an_input_its_assay_does_not_have(), test_a_scenario_refuses_departing_replicates_that_are_not_a_minority(), test_an_id_names_exactly_one_scenario() (+13 more)

### Community 62 - "Binding Form Model"
Cohesion: 0.08
Nodes (36): _dba(), _diluted(), _dye_alone(), _gda(), _h2g(), _hg2(), _ida(), _same() (+28 more)

### Community 63 - "Session Model State"
Cohesion: 0.09
Nodes (23): competitive_species_point(), _assert_close(), _brackets_root(), _certify_free(), _check_competitive(), _check_stepwise(), _exact_root(), _host_balance() (+15 more)

### Community 64 - "Interval Chart Widget"
Cohesion: 0.07
Nodes (5): EnsightReader, _minimal_ensight(), _read_legacy_var_signal(), TestParsing, TestSniffing

### Community 65 - "Binding View"
Cohesion: 0.08
Nodes (29): _bounded_solve(), _rank(), test_the_reference_counts_in_n_minus_p_only_what_its_best_fit_fitted(), test_the_reference_counts_no_binding_constant_its_best_fit_left_on_a_bound_of_the_box(), test_the_reference_cuts_a_one_ka_profile_at_the_plain_f_test_where_its_fit_pins_a_coefficient(), _axis(), _column_rank(), _on_box() (+21 more)

### Community 66 - "Sensitivity View Blocks"
Cohesion: 0.07
Nodes (12): _extract_metadata(), _find_bmg_sheet(), _find_header_row(), is_bmg_workbook(), parse_bmg_workbook(), XlsxReader, TestBMGDetection, TestBMGParse (+4 more)

### Community 67 - "Validation Scenario IDs"
Cohesion: 0.06
Nodes (14): AdditionError, baseline_fit(), heatmap_result(), shared_source_result(), sobol_result(), stopped_result(), two_ka_result(), test_budget_rows_of_a_run_with_known_elasticities() (+6 more)

### Community 68 - "Validation Statistics Ladder"
Cohesion: 0.08
Nodes (22): released(), _absolute_tolerance_host(), _diluted_score(), _gda_assay(), _gda_scores(), _released(), test_a_diluted_fit_with_a_shared_source_verifies_on_its_own_data(), test_a_file_naming_an_arithmetic_this_version_does_not_have_is_not_checked() (+14 more)

### Community 69 - "EnSight File Reader"
Cohesion: 0.08
Nodes (3): SourceEntry, UncertaintyForm, test_an_assay_with_no_association_constant_states_nothing_and_says_why()

### Community 70 - "Binding View Tests"
Cohesion: 0.07
Nodes (18): _count_thresholds(), _ladder_by_paths(), test_a_case_that_is_exactly_nominal_is_failed_about_one_time_in_fifty(), test_a_coverage_rate_fails_only_when_the_draws_put_it_below_the_level(), test_a_coverage_rate_the_data_put_above_bradley_s_far_end_is_a_pass_called_conservative(), test_a_ladder_of_one_stage_is_one_look(), test_a_lower_limit_claim_is_the_same_rule_the_other_way_round(), test_a_test_at_the_5_per_cent_level_fails_only_when_it_rejects_too_often() (+10 more)

### Community 71 - "BMG Workbook Parser"
Cohesion: 0.07
Nodes (20): export_batch(), ExportableArtefact, boundary(), _broken(), _Emitter, _export_batch(), _export_plot(), _export_raw_data() (+12 more)

### Community 72 - "Fit and Import Actions"
Cohesion: 0.07
Nodes (21): _magnitude(), state_binding(), _tab_order(), test_a_condition_that_cannot_be_read_shows_no_number_under_input_uncertainty(), test_a_dye_alone_file_sets_the_signal_bounds_to_what_it_measured(), test_a_dye_alone_file_the_data_checks_refuse_is_named_with_the_refusal_itself(), test_a_stock_typed_in_its_field_reaches_the_fit_in_the_unit_shown(), test_each_bound_field_is_named_with_the_glossary_name_and_its_unit() (+13 more)

### Community 73 - "Jasco File Reader"
Cohesion: 0.06
Nodes (7): concentration_problem(), _in_file(), at(), _molar_text(), _no_measurements(), _whose(), InvalidData

### Community 74 - "Titration Simulation"
Cohesion: 0.08
Nodes (16): Check, matches(), Criterion, _chance_fail(), _criterion_text(), _family(), Rate, _rate_table() (+8 more)

### Community 75 - "Input Uncertainty Controls"
Cohesion: 0.08
Nodes (24): _colours(), _fitted(), _import(), _items(), _many(), _marks(), _painted(), session() (+16 more)

### Community 76 - "Saved Figure Tests"
Cohesion: 0.07
Nodes (16): jobs(), test_a_job_that_dies_is_stored_as_an_error_under_its_own_key(), test_a_pool_that_never_finishes_a_row_ends_the_run_rather_than_looping(), test_the_jobs_a_dead_pool_left_unanswered_go_on_a_new_one(), one_pool(), test_every_case_of_a_check_has_its_own_id(), case_by_id(), _case() (+8 more)

### Community 77 - "Reader Registry Protocol"
Cohesion: 0.09
Nodes (4): JascoReader, _minimal_jasco(), TestParsing, TestSniffing

### Community 78 - "Measurements View"
Cohesion: 0.09
Nodes (26): _concentration_keys(), _form(), test_a_binding_constant_is_entered_in_inverse_molar(), test_a_bound_set_from_code_is_the_very_number_it_was_written_from(), test_a_condition_that_cannot_be_used_is_named_and_reaches_no_fit_as_a_number(), test_a_dye_alone_bound_is_used_as_shown_so_retyping_it_changes_nothing(), test_a_lower_bound_above_the_upper_one_is_refused(), test_a_signal_parameter_has_no_upper_limit_until_one_is_entered() (+18 more)

### Community 80 - "Dilution Recovery Fitting"
Cohesion: 0.09
Nodes (4): _InputRow, _SourceRow, UncertaintyView, test_every_control_locks_while_a_run_reads_the_statement()

### Community 81 - "Variable Projection Profiles"
Cohesion: 0.06
Nodes (9): SensitivityRunError, _Boundary, unexpected(), SensitivityWorker, test_worker_delivers_a_held_back_count_as_soon_as_a_cancel_is_seen(), run(), test_worker_reports_an_unexpected_failure_in_plain_words(), written() (+1 more)

### Community 82 - "Graph CI Workflow"
Cohesion: 0.07
Nodes (15): and_join(), fmt_bound_note(), fmt_rmse(), fmt_unit_pretty(), stated_uncertainty(), fit_cue(), SourceStatement, stated_sources() (+7 more)

### Community 83 - "Session Lifecycle Tests"
Cohesion: 0.05
Nodes (36): concurrency, group, env, ANTHROPIC_API_KEY, ANTHROPIC_MODEL, GRAPHIFY_NO_BACKUP, PYTHONHASHSEED, default (+28 more)

### Community 84 - "Results Serialization Tests"
Cohesion: 0.10
Nodes (7): BindingView, _BoundRow, _caption(), _clear(), _ConditionRow, _grid(), _name()

### Community 85 - "Build and Release Workflow"
Cohesion: 0.09
Nodes (18): verify_imported_result(), fitted(), _legacy(), _measurement_set(), _round_trip(), _score(), test_a_file_scored_on_every_replicate_is_rescored_on_the_ones_the_fit_used(), test_a_fit_records_the_equilibrium_arithmetic_its_scores_were_computed_with() (+10 more)

### Community 86 - "Confidence View Tests"
Cohesion: 0.07
Nodes (6): _make_hg2_data(), _homoscedastic(), _projection(), _single(), test_interval_covers_the_true_ka_at_about_the_stated_rate_and_is_no_wider_than_that_takes(), test_two_ka_profile_nodes_equal_a_brute_force_minimum_over_the_other_ka()

### Community 87 - "Uncertainty View Tests"
Cohesion: 0.06
Nodes (35): runs-on, steps, strategy, jobs, build, publish_release, os, name (+27 more)

### Community 88 - "Session Export Actions"
Cohesion: 0.12
Nodes (8): prepare_plot_data(), _noisy_ms(), _per_replicate_record(), _simple_fit_result(), _simple_ms(), TestMeanFollowsTheFittedReplicates, TestPrepPlotDataFits, TestPrepPlotDataReplicas

### Community 90 - "Replica Signal Access"
Cohesion: 0.07
Nodes (23): top(), residual(), test_a_gap_inside_one_search_cell_is_reported_as_the_fixed_input_interval_reports_it(), test_an_accepted_stretch_inside_one_search_cell_extends_the_interval_as_far_as_the_fixed_input_one(), test_an_accepted_stretch_past_a_step_of_the_cut_off_is_inside_the_input_aware_interval_too(), _vanishing(), _grid_projection(), _independent_one_ka() (+15 more)

### Community 92 - "Fit View Reproduction"
Cohesion: 0.15
Nodes (19): _data(), _range(), _shown(), test_a_double_click_resets_the_view(), test_a_pinch_zooms(), test_a_plain_wheel_over_the_plot_scrolls_the_page_that_holds_it(), test_a_theme_change_keeps_the_zoom(), test_another_display_unit_frames_the_plot_again() (+11 more)

### Community 93 - "CSV File Reader"
Cohesion: 0.11
Nodes (13): axis_text_problems(), check(), clashing_names(), cut_axis_text(), cut_headers(), cut_labels(), cut_sideways(), interactive() (+5 more)

### Community 94 - "Plot Zoom Navigation"
Cohesion: 0.11
Nodes (19): _additions_only_fit(), _aware_fit(), _profile(), _show(), _shown(), _split_fit(), test_a_closed_end_far_below_the_others_never_reads_zero(), test_a_constant_with_no_interval_is_named_beside_the_one_drawn() (+11 more)

### Community 95 - "Per-Replicate Fit Tests"
Cohesion: 0.08
Nodes (4): parse_number(), SimulationProblem, test_fit_in_new_session_carries_the_data_as_shown_and_only_the_conditions(), test_settings_survive_a_save_and_load()

### Community 96 - "Imported Result Verification"
Cohesion: 0.08
Nodes (17): build_artefacts(), _write_raw_csv(), _write_raw_txt(), _write_results_csv(), _write_results_json(), _write_results_txt(), run(), made_on() (+9 more)

### Community 97 - "Concentration Vector IO"
Cohesion: 0.10
Nodes (4): _as_float(), TxtReader, TxtWriter, TestTxtReader

### Community 98 - "Tab-Separated Reader Writer"
Cohesion: 0.09
Nodes (14): section_html(), help_off_screen(), _plain(), test_each_settings_side_panel_is_explained_in_its_section(), test_every_section_uses_one_heading_convention(), test_every_section_with_a_demo_plot_ends_on_its_demo_ida_example(), test_no_help_opens_as_a_modal_dialog_with_its_own_buttons(), test_the_binding_model_section_follows_the_model_chosen() (+6 more)

### Community 100 - "Main Window Views"
Cohesion: 0.11
Nodes (19): _data(), _holding(), make_model(), build(), _state(), test_a_cancelled_fit_leaves_the_previous_result_as_it_was(), test_a_condition_hides_the_fit_once_its_edit_is_finished_and_setting_it_back_shows_it_again(), test_a_fit_that_cannot_start_says_why() (+11 more)

### Community 101 - "Results File Provenance Checks"
Cohesion: 0.09
Nodes (28): Binding model view, Fit results view, Help window, Input-aware, Input uncertainty view, Inputs as entered, Ka confidence view, Measurements view (+20 more)

### Community 102 - "Session Model Consistency Tests"
Cohesion: 0.11
Nodes (14): _open_menu(), _open_window(), _point_at(), render(), _settle(), _snapshot(), _wait(), test_a_pointer_with_no_plot_on_screen_is_refused() (+6 more)

### Community 103 - "Parameter Summary Reporting"
Cohesion: 0.12
Nodes (5): ExportMultipleDialog, _row(), _data(), test_export_prefix_is_reused_only_for_the_same_dataset(), test_a_folder_that_cannot_be_made_is_said_in_plain_words()

### Community 105 - "Help Window Text"
Cohesion: 0.14
Nodes (13): _accent_pixels(), check_window(), _name(), open_menu(), open_sections(), openers(), problems(), _host() (+5 more)

### Community 106 - "Measurement Identity Keys"
Cohesion: 0.10
Nodes (12): _demo(), _fit(), fits(), _holding(), _inconsistencies(), second(), _signals(), test_an_edit_is_said_once() (+4 more)

### Community 107 - "Concentration Data Validation"
Cohesion: 0.11
Nodes (5): extract_concentrations_from_file(), read_raw_concentrations(), save_concentration_vector(), TestConcentrationRoundTrip, TestExtractConcentrations

### Community 108 - "Multi-File Replicate Loading"
Cohesion: 0.10
Nodes (5): describe(), describe_log10(), linear_regression(), TestDescribe, TestLinearRegression

### Community 109 - "Fit Result Serialization"
Cohesion: 0.10
Nodes (14): qapp(), test_every_painted_component_of_the_fitted_demo_gets_its_room_and_no_plot_header_is_cut(), _wait(), qapp(), test_every_menu_of_the_fitted_demo_fits_its_rows_and_its_window_and_marks_its_choice(), _wait(), settle(), sweep() (+6 more)

### Community 110 - "Empty States and Demo"
Cohesion: 0.13
Nodes (15): _button(), _offered_folders(), _on_screen(), test_a_save_offers_the_folder_of_the_data_it_was_made_from(), test_every_empty_view_offers_load_data_and_the_demo_and_draws_no_bare_axes(), test_export_several_offers_no_folder_of_the_bundled_examples(), test_no_save_after_the_demo_offers_a_folder_inside_the_app(), test_no_view_says_there_is_no_analysis_while_it_runs() (+7 more)

### Community 111 - "Concentration Grid Editing"
Cohesion: 0.09
Nodes (11): fmt_param(), fmt_param_plain(), plain_label(), _subscript(), row(), Spread, spread(), test_every_parameter_and_input_is_named_from_one_label_in_every_view() (+3 more)

### Community 112 - "Slider Knob Scaling"
Cohesion: 0.10
Nodes (8): test_the_command_renders_every_reference_screen_in_both_themes(), qapp(), test_the_fitted_state_is_drawn_after_the_fit_and_its_profile(), noting_snapshot(), test_the_heatmap_state_reads_the_cell_under_the_pointer(), archive(), previous_release(), row()

### Community 113 - "GUI Layout Rule Checks"
Cohesion: 0.09
Nodes (26): Decisions the owner keeps, Eight claims of the paper, Tolerances with scientific meaning (1-5), Test-suite pass: brief (brief.md), BI-1 Bit-for-bit equality (path with nothing stated), CI-12 Interval on noise-free data, Claims of the paper and their support, Core property catalogue (properties.md) (+18 more)

### Community 116 - "Simulation View"
Cohesion: 0.14
Nodes (4): Knob, _three_figures(), unit_text(), _KnobRow

### Community 117 - "Simulation Plots and Overlay"
Cohesion: 0.10
Nodes (9): test_every_drawn_point_is_judged_as_the_interval_judges_it(), _addition_errors(), _clean_signal(), _entry_errors(), ka_keys(), _normal_quantile(), _point_totals(), _truth() (+1 more)

### Community 119 - "Update Check Lifecycle Tests"
Cohesion: 0.12
Nodes (10): checks(), dialogs(), _ScriptedCheck, _settle(), _SlowToEnd, test_a_check_that_reported_is_deleted_only_once_its_thread_has_ended(), test_a_finished_check_lets_go_of_itself_and_not_of_the_check_that_replaced_it(), test_asking_for_a_check_while_one_is_running_says_so() (+2 more)

### Community 120 - "Fit Cancellation Test Stubs"
Cohesion: 0.10
Nodes (10): test_a_change_in_how_a_row_is_generated_or_scored_retires_the_rows(), test_another_numpy_or_scipy_retires_the_rows(), test_changing_what_the_code_does_retires_the_rows(), test_rewording_a_docstring_keeps_the_rows(), test_the_hash_covers_every_package_a_fit_goes_through(), _list_cases(), _list_checks(), main() (+2 more)

### Community 121 - "Sensitivity Export Fixtures"
Cohesion: 0.11
Nodes (4): tag_text(), SimulationPlots, species_pen(), power_of_ten()

### Community 122 - "Session Model Rule Tests"
Cohesion: 0.13
Nodes (15): _homoscedastic(), _no_number_above(), _single(), test_a_dba_edge_the_data_cannot_close_stays_open_however_high_the_bound_reaches(), test_a_fit_that_held_every_input_as_entered_draws_one_curve(), test_a_ka_bound_far_above_any_real_affinity_still_has_a_curve_at_every_point(), test_a_ka_the_model_cannot_be_solved_at_is_no_fit_rather_than_an_error(), profile_up_to() (+7 more)

### Community 124 - "Replicate Outlier Detection"
Cohesion: 0.10
Nodes (9): _draw(), fit_profile(), rows(), JointRegion, _with_points(), q_min(), test_per_replicate_profile_is_the_profile_of_the_average(), test_the_tab_draws_the_penalised_profile_the_fit_itself_made() (+1 more)

### Community 125 - "Update Check and Download"
Cohesion: 0.10
Nodes (12): _cut_interval(), _interval(), edge(), _read_steps(), halve(), _scan_turns(), scan(), test_a_gap_between_two_accepted_points_where_the_cut_off_steps_makes_the_interval_split() (+4 more)

### Community 126 - "Download Worker Dialog"
Cohesion: 0.13
Nodes (13): FitCancelled, watchful_fit(), run(), watchful_sensitivity(), run(), dialogs(), watchful_profile(), watchful() (+5 more)

### Community 127 - "Session Copy and Cancellation"
Cohesion: 0.13
Nodes (4): is_newer(), newest_release(), test_a_beta_build_is_offered_the_newest_published_release_beta_or_stable(), TestIsNewer

### Community 128 - "Unit Display Formatting"
Cohesion: 0.10
Nodes (4): DownloadWorker, _os_label(), _pick_asset(), UpdateAvailableDialog

### Community 130 - "Validation Check Rows"
Cohesion: 0.17
Nodes (12): _cochran_limit(), replicate_outliers(), _replicate_projection(), _replicates(), test_a_replicate_that_needs_another_ka_is_excluded_by_name(), test_a_replicate_three_times_noisier_than_the_others_is_left_out_for_its_scatter(), test_every_replicate_kept_passes_the_limit_while_the_allowance_lasts(), test_replicates_that_share_ka_and_scatter_are_all_kept() (+4 more)

### Community 134 - "Titration Data and Plot Axes"
Cohesion: 0.11
Nodes (8): _equal(), TitrationData, _axes(), _drawn_text(), test_each_axis_text_size_is_one_even_step_up_at_one_weight(), test_the_axes_grow_with_the_text_in_even_steps_and_keep_it_whole(), test_the_x_axis_title_of_a_saved_figure_is_whole_at_every_size(), _title_font()

### Community 135 - "Dilution Conditions"
Cohesion: 0.12
Nodes (9): _dye_alone_help(), help_html(), test_an_untouched_form_states_the_defaults_with_constant_totals(), test_switching_the_unit_keeps_the_concentration(), test_the_help_describes_the_model_and_each_of_its_parameters(), test_the_help_explains_only_what_the_model_offers(), test_the_help_headings_are_in_sentence_case(), test_the_help_names_the_views_as_the_window_does() (+1 more)

### Community 136 - "Session Data Edits and Clearing"
Cohesion: 0.11
Nodes (6): test_choosing_a_model_in_its_menu_reaches_the_session(), test_before_any_fit_the_view_says_what_to_do_with_the_platform_s_shortcut(), test_before_any_fit_the_view_says_what_to_do_with_the_platform_s_shortcut(), test_an_assay_with_no_association_constant_offers_no_analysis_and_says_why(), test_before_any_run_the_view_says_what_to_do_with_the_platform_s_shortcut(), test_a_shared_source_is_stated_on_its_own_row_with_its_problems()

### Community 137 - "Session Closing Tests"
Cohesion: 0.23
Nodes (3): _caption(), _column(), _widget()

### Community 138 - "Main Window Tests"
Cohesion: 0.18
Nodes (11): _cue(), _fitted(), _same(), session(), test_fit_results_and_plot_appearance_draw_one_plot_whatever_the_replicate_display(), test_measurements_draws_the_same_points_raw_with_no_curve(), test_measurements_names_the_fitted_value_and_opens_fit_results(), test_the_cue_is_gone_while_a_fit_runs() (+3 more)

### Community 139 - "Units and Fit Pipeline Design"
Cohesion: 0.16
Nodes (11): _demo_ms(), _independent_fit(), _regular_grid_size(), test_a_gap_in_the_accepted_ka_values_is_reported_as_a_split_interval(), test_a_one_ka_profile_is_cut_at_one_level_where_the_fit_pins_a_signal_parameter(), test_a_profile_whose_fits_pin_nothing_the_best_fit_leaves_free_is_cut_at_one_level(), test_ida_demo_interval_matches_the_reference(), test_narrowing_a_coefficient_bound_never_raises_the_profile() (+3 more)

### Community 140 - "Fit Worker Cleanup Tests"
Cohesion: 0.14
Nodes (10): _hg2_ms(), _independent_ssr(), _projection(), test_a_profile_asked_to_stop_ends_at_its_next_solve(), test_stated_additions_widen_the_joint_region_and_its_bands_as_they_widen_the_reported_intervals(), test_the_joint_region_and_each_interval_are_cut_at_the_fits_own_design_effects(), test_the_joint_region_holds_the_best_fit_and_only_pairs_that_clear_the_joint_cut_off(), test_the_penalised_curve_lies_above_the_fixed_input_one() (+2 more)

### Community 141 - "Plain Text Labels"
Cohesion: 0.13
Nodes (17): Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save), Pint units audit, au = [signal] dimension fix, core/units.py (reference), core/pipeline/fit_pipeline.py (reference), core/optimizer/scaling.py _scale_factor (reference), test_registry_units.py (reference), Pint practical reference (+9 more)

### Community 142 - "Shared Error Sources"
Cohesion: 0.15
Nodes (3): species_groups(), test_a_single_replicate_or_a_lawless_overlay_is_refused_in_plain_words(), test_reading_the_noise_takes_the_fitters_noise_law_in_the_fields_units()

### Community 143 - "Budget Validation Cases"
Cohesion: 0.20
Nodes (6): fit_view(), TestFitViewAtMovedInputs, signal(), test_a_stepwise_file_is_checked_at_the_precision_of_its_free_ligand_solve(), result_off_by(), solve()

### Community 147 - "Results Export and Import"
Cohesion: 0.13
Nodes (15): DBA host-to-dye titration data, Dye-alone calibration data, GDA titration data, IDA titration data, Data meta data readme, Dye-alone linear fit results, SupraSimFit design system, One meaning per colour principle (+7 more)

### Community 150 - "Documentation Currency Tests"
Cohesion: 0.16
Nodes (5): _escape(), fmt_against(), fmt_percent(), fmt_shift(), TestFmtShift

### Community 151 - "Input-Aware Documentation Tests"
Cohesion: 0.14
Nodes (8): average_fit(), dialogs(), diluted_fit(), diluted_fitted(), fit(), fitted(), slow_fit(), fake()

### Community 153 - "Slider Widget"
Cohesion: 0.14
Nodes (6): _diluted_data(), make_session(), build(), qapp(), test_a_diluted_fit_with_a_shared_source_is_read_back_as_the_fit_it_was(), _wait_until()

### Community 154 - "Titration Plot Widget"
Cohesion: 0.20
Nodes (4): fmt_interval_html(), fmt_interval_plain(), _interval_text(), TestFmtInterval

### Community 156 - "Per-Replicate Fit Recovery"
Cohesion: 0.14
Nodes (6): _live_texts(), test_no_live_text_names_machinery_the_app_does_not_have(), test_the_architecture_table_names_every_pipeline_module(), test_the_documents_name_the_fit_the_app_performs(), test_the_scan_reaches_the_texts_a_reader_and_the_program_depend_on(), test_the_validation_readme_lists_every_check_with_its_claim_and_criterion()

### Community 157 - "Uncertainty Spread Bars"
Cohesion: 0.18
Nodes (7): coverage_rows(), test_a_case_stops_only_once_every_check_reading_it_has_passed_as_well(), test_a_case_that_fails_at_the_first_stage_goes_on_to_the_next(), test_a_case_whose_rate_has_passed_stops_where_it_is(), test_a_one_step_null_case_can_fail_alone_and_pass_only_in_its_pooled_row(), test_an_undecided_case_goes_on_and_a_case_with_nothing_judged_yet_goes_on_too(), _case_passed()

### Community 158 - "Word-Breaking Label"
Cohesion: 0.18
Nodes (5): _parameter_vector(), _record_assay(), _reproduces(), _unmarked_slack(), test_other_data_move_the_scores_of_every_fixture_past_the_check()

### Community 159 - "Fit Config Serialization"
Cohesion: 0.17
Nodes (5): _score_on(), test_a_file_written_before_intervals_carries_none(), test_a_multi_start_file_of_this_branch_verifies_on_its_own_numbers(), test_a_released_file_scored_on_every_replicate_is_rescored_on_the_ones_it_used(), test_a_released_file_whose_numbers_reproduce_is_shown_unchanged()

### Community 161 - "Conditions Form Layout"
Cohesion: 0.19
Nodes (6): curve(), Curve, deviance(), _log_extent(), _read(), curve()

### Community 166 - "Plot Zoom and Pan"
Cohesion: 0.20
Nodes (4): FitWorker, test_a_worker_failure_names_the_step_and_the_log(), test_a_fit_the_pipeline_refuses_is_reported_in_its_own_words(), raising()

### Community 167 - "Sensitivity Panel Tests"
Cohesion: 0.22
Nodes (5): test_duplicate_opens_a_session_stating_everything_the_original_states_and_holding_no_results(), test_loading_into_a_new_session_and_choosing_no_file_leaves_the_sessions_as_they_were(), test_the_number_shortcuts_reach_the_sessions_in_order(), test_the_side_panel_toggle_hides_the_side_panel_of_every_view(), window()

### Community 168 - "Test Store Fixtures"
Cohesion: 0.22
Nodes (4): _canonical_unit(), fmt_unit_html(), replicate_line(), TestFmtUnitHtml

### Community 170 - "Interval Widening Reasons"
Cohesion: 0.25
Nodes (3): _Accepter, _Fallback, _Rejecter

### Community 172 - "Sidebar and Status Bar"
Cohesion: 0.22
Nodes (4): icon(), pixmap(), svg(), test_every_icon_is_valid_svg()

### Community 174 - "Error Warning Handling"
Cohesion: 0.22
Nodes (3): _nearer_bound(), _rest_coefficients(), _rest_on_bounds()

### Community 175 - "Side Panel Label Width"
Cohesion: 0.31
Nodes (3): demo(), _free_dropped_widgets(), qapp()

### Community 178 - "Stepwise Assay Registration"
Cohesion: 0.25
Nodes (5): figure_head(), PlotHeader, PlotNavigation, Plots (Design §7), Saved figure

### Community 183 - "Replicate Fit Quality Scores"
Cohesion: 0.29
Nodes (7): SupraSimFit Readme, data/Readme.md (reference), docs/scientific-summary.md (reference), Sinn et al. 2019 CB8 indicator-displacement assay, Sinn et al. 2020 guest-displacement assay, SupraSimFit desktop app, validation/README.md (reference)

### Community 189 - "Status Dot Widget"
Cohesion: 0.33
Nodes (6): Bates & Watts 1988, F-test profile interval, Hodges & Sargent 2001, Input-aware penalised profile interval, Raue et al. 2009, Signal coefficient degeneracy

### Community 191 - "On-Bound Estimate Display"
Cohesion: 0.33
Nodes (3): _proportional_replicates(), test_a_profile_handed_no_weights_is_unweighted_whatever_the_replicates_show(), test_the_profile_of_replicated_data_given_the_fits_own_weights_and_design_effects_is_that_fit()

### Community 192 - "R² Formatting"
Cohesion: 0.33
Nodes (3): _strict_local_minima(), test_the_profiled_residuals_fall_and_rise_once_across_the_tight_binding_decades(), absolute_tolerance_host()

### Community 198 - "Dialog Recording Fixtures"
Cohesion: 0.50
Nodes (4): Dilution of fixed totals, Scaling identity of elasticities, Sobol' 2001, Sobol' variance decomposition

### Community 199 - "Stepwise Release Precision"
Cohesion: 0.50
Nodes (4): ASDSE/SupraSimFit#66, NL-5 Share recovers noise shape (rate), E. The noise law (NL-1–NL-8), I. Model checking (DG-1–DG-8)

### Community 202 - "Validation Seed Ladder"
Cohesion: 0.67
Nodes (3): Input conflict statistic, Lack-of-fit F test and runs test, Holm-combined verdict

### Community 203 - "Binding Constant Profiles"
Cohesion: 0.67
Nodes (3): Hadi & Simonoff 1993, Replicate forward search and Cochran test, Replicates averaged, not pooled

## Ambiguous Edges - Review These
- `Variable projection fit` → `Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save)`  [AMBIGUOUS]
  docs/fitting_workflow.jpg · relation: conceptually_related_to

## Knowledge Gaps
- **73 isolated node(s):** `uv`, `fitting-app`, `Bradley, Robustness? (1978)`, `Buehler, Some validity criteria for statistical inferences (1959)`, `SimulationForm` (+68 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3948 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **91 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SessionModel` connect `Measurement Set Tests` to `Reference Screen Rendering`, `Reference F-Test Profiles`, `Theme and Figure Painting`, `Linearised Projected Fits`, `Session Data and Replicates`, `Fit Result Container`, `Datasets and Design System`, `Joint Confidence Region`, `Painted Text and Axes`, `Budget and Analysis Form`, `Validation Table Tests`, `Dye-Alone Calibration Assay`, `Error Model Entry Form`, `User-Facing Labels`, `Fit Diagnostics Serialization`, `Plot Zoom and Pan`, `Dark Mode Appearance`, `Dataset Loading`, `Ka Grid Intervals`, `Session Editing and Status`, `Binding Conditions Entry`, `Session Display State`, `Stepwise Reference Solve`, `EnSight File Reader`, `Plot Appearance Tests`, `Dilution Recovery Fitting`, `Variable Projection Profiles`, `Graph CI Workflow`, `Results Serialization Tests`, `Plot Zoom Navigation`, `Per-Replicate Fit Tests`, `Fit Results View`, `Main Window Views`, `Background Sensitivity Runner`, `Measurement Identity Keys`, `Empty States and Demo`, `GUI Render Test Helpers`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 200 inferred relationships involving `AssayType` (e.g. with `BaseAssay` and `DBAAssay`) actually correct?**
  _`AssayType` has 200 INFERRED edges - model-reasoned connections that need verification._
- **What connects `uv`, `fitting-app`, `Bradley, Robustness? (1978)` to the rest of the system?**
  _73 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Error Model Sources` be split into smaller, more focused modules?**
  _Cohesion score 0.02244668911335578 - nodes in this community are weakly interconnected._
- **Why does `AssayType` connect `Theme and Figure Painting` to `Error Model Sources`, `Assay Module Definitions`, `Reference Screen Rendering`, `Validation Check Rows`, `Linearised Projected Fits`, `Input-Aware Fitting`, `IDA Assay Fitting Pipeline`, `Export Multiple Dialog`, `Input Uncertainty Specs`, `Dilution Conditions`, `Sensitivity Result Formatting`, `Session Data Edits and Clearing`, `Main Window Tests`, `Menu and Popover Painting`, `Shared Error Sources`, `Fit Result Container`, `Hidden Fits Tests`, `Variance Budget Computation`, `Painted Text and Axes`, `Units and Fit Pipeline Design`, `Simulation Settings`, `Profile Likelihood Fitting`, `Noise Law Model`, `Card and Label Widgets`, `Budget and Analysis Form`, `Slider Widget`, `Validation Table Tests`, `Parameter Summary Formatting`, `Word-Breaking Label`, `Base Assay Class`, `User-Facing Labels`, `Fit Refusal Messages`, `Validation Coverage Checks`, `Validation Store Tests`, `Sensitivity Panel Tests`, `Path Problem Geometry`, `Dataset Loading`, `Validation Data Generation`, `Ka Grid Intervals`, `Measurement Set Tests`, `Session Editing and Status`, `Replica Display Labels`, `Binding Conditions Entry`, `Binding Help and Tests`, `Validation Run Jobs`, `EnSight File Reader`, `Fit and Import Actions`, `Input Uncertainty Controls`, `Measurements View`, `Graph CI Workflow`, `Replica Signal Access`, `Plot Zoom Navigation`, `Per-Replicate Fit Tests`, `Imported Result Verification`, `Tab-Separated Reader Writer`, `Fit Results View`, `Main Window Views`, `Measurement Identity Keys`, `Concentration Grid Editing`, `GUI Render Test Helpers`, `Simulation Plots and Overlay`, `Session Model Rule Tests`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 34 inferred relationships involving `ErrorModel` (e.g. with `FitConfig` and `reports_conditional()`) actually correct?**
  _`ErrorModel` has 34 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `Variable projection fit` and `Fitting workflow flowchart (load data, generate parameter sets, optimize, filter by RMSE/R², aggregate per replica, save)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._