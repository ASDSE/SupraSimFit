"""Do the point weights of a sensitivity run reach every worker process?

Runs the batch and the weights of
``tests/integration/test_sensitivity_workers.py::test_the_point_weights_of_the_run_reach_every_worker_process``
over real worker processes, and compares each pooled result with the same perturbation
fitted in this process with the weights, and with the pooled run made without weights.

Usage, from the repository root:
QT_QPA_PLATFORM=offscreen uv run python -m docs.testing.evidence.scripts.point_weights
"""

import multiprocessing

import numpy as np

import core.pipeline.sensitivity as sens
import tests.integration.test_sensitivity_workers as t
from core.pipeline.noise import NoiseBasis, NoiseLaw


def main():
    batch = t.batch.__wrapped__()
    batch['perturbations'] = batch['perturbations'][: 4 * sens._PARALLEL_MIN_JOBS]
    signal = batch['ms'].average_signal()
    law = NoiseLaw(NoiseBasis.REPLICATES, share=1.0, reference=float(np.sqrt(np.mean(signal**2))), n_replicates=3)
    weights = law.weights(signal)

    alive = []
    weighted = t._evaluate(
        batch,
        on_result=lambda index, value: alive.append(len(multiprocessing.active_children())),
        should_cancel=lambda: False,
        point_weights=weights,
    )
    equal = t._evaluate(batch, on_result=lambda index, value: None, should_cancel=lambda: False)

    same_params = same_r2 = differs = 0
    for (offsets, _), in_pool, unweighted in zip(batch['perturbations'], weighted, equal):
        here = sens._fit_perturbed(
            batch['ms'],
            batch['assay_cls'],
            batch['x_base'],
            batch['base_conditions'],
            offsets,
            batch['fit_config'],
            point_weights=weights,
        )
        same_params += in_pool[0] == here[0]
        same_r2 += in_pool[1] == here[1]
        differs += in_pool[0]['Ka_guest'] != unweighted[0]['Ka_guest']
    n = len(batch['perturbations'])
    print(f'worker processes alive at each result: min {min(alive)}, max {max(alive)}')
    print(f'jobs {n}; length of a result {len(weighted[0])}')
    print(f'pooled weighted == in-process weighted: parameters {same_params}/{n}, R2 {same_r2}/{n}')
    print(f'pooled weighted Ka_guest != pooled unweighted Ka_guest: {differs}/{n}')


if __name__ == '__main__':
    main()
