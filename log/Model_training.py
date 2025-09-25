2025-09-25 06:21:15,695 - Model_training.py - INFO - Loaded preprocessed data from Artifacts/Preprocesses
2025-09-25 06:21:15,695 - Model_training.py - INFO - Starting model comperison...
2025-09-25 06:21:15,695 - Model_training.py - INFO - Training RandomForest...
2025-09-25 06:22:47,547 - Model_training.py - INFO - Best Params for RandomForestRegressor: {'max_depth': None, 'max_features': 'log2', 'n_estimators': 200}
2025-09-25 06:22:47,548 - Model_training.py - INFO - Best Score for RandomForestRegressor: 0.7128
2025-09-25 06:22:47,549 - Model_training.py - INFO - Training GradientBoosting...
2025-09-25 06:23:58,102 - Model_training.py - INFO - Best Params for GradientBoostingRegressor: {'learning_rate': 0.05, 'max_depth': 5, 'n_estimators': 200}
2025-09-25 06:23:58,103 - Model_training.py - INFO - Best Score for GradientBoostingRegressor: 0.7177
2025-09-25 06:23:58,147 - Model_training.py - INFO - Best Model: GradientBoostingRegressor
2025-09-25 06:23:58,148 - Model_training.py - INFO - Best Params: {'learning_rate': 0.05, 'max_depth': 5, 'n_estimators': 200}
2025-09-25 06:23:58,149 - Model_training.py - INFO - Best Score: 0.7177
2025-09-25 06:23:58,171 - Model_training.py - INFO - Model saved successfully at Artifacts/Models\best_model.pkl
