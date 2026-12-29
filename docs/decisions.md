1. Used NASA's C-MAPSS turbofan data:

   1. Simulated turbofan-engine dataset used for RUL prediction.
   2. Publicly available
   3. Contains multivariate engine-cycle data, training run-to-failure trajectories, test trajectories and separate RUI labels.
   4. Each engine starts out healthy then develops a fault
   5. However, a fundamental limitation is that the data is from simulations, not from real aircrafts.
2. Started with FD001 only:

   1. 100 training + 100 testing engines, one operating condition and one fault type (HPC degradation).
3. Predicting a service decision, not just remaining life:

   1. Clear-cut decisions for maintenance team, not just a passive RUL metric.

4\. Added compression efficiency as a feature, since it measures wear directly while raw sensors only show a change. However, limitation in assuming gamma stays constant as it falls as air gets hotter, however we are only interested in the change in efficiency, not the actual value.

