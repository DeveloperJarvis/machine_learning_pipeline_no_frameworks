@echo off

REM Root directory
@REM set ROOT=log_pattern_detection_tool
set ROOT=.

REM Create directories if they do not exist
call :create_folder "%ROOT%"
call :create_folder "%ROOT%\config"
call :create_folder "%ROOT%\data"
call :create_folder "%ROOT%\data\fixtures"
call :create_folder "%ROOT%\data\interim"
call :create_folder "%ROOT%\data\interim\cleaned"
call :create_folder "%ROOT%\data\metadata"
call :create_folder "%ROOT%\data\metadata\dataset_cards"
call :create_folder "%ROOT%\data\metadata\schemas"
call :create_folder "%ROOT%\data\metadata\statistics"
call :create_folder "%ROOT%\data\processed"
call :create_folder "%ROOT%\data\processed\features"
call :create_folder "%ROOT%\data\processed\features\classification"
call :create_folder "%ROOT%\data\processed\features\regression"
call :create_folder "%ROOT%\data\processed\labels"
call :create_folder "%ROOT%\data\processed\labels\classification"
call :create_folder "%ROOT%\data\processed\labels\regression"
call :create_folder "%ROOT%\data\raw"
call :create_folder "%ROOT%\data\raw\classification"
call :create_folder "%ROOT%\data\raw\classification\binary"
call :create_folder "%ROOT%\data\raw\classification\multiclass"
call :create_folder "%ROOT%\data\raw\external"
call :create_folder "%ROOT%\data\raw\regression"
call :create_folder "%ROOT%\data\splits"
call :create_folder "%ROOT%\data\versioning"
call :create_folder "%ROOT%\docs"
call :create_folder "%ROOT%\examples"
call :create_folder "%ROOT%\examples\classification"
call :create_folder "%ROOT%\examples\end_to_end"
call :create_folder "%ROOT%\examples\evaluation"
call :create_folder "%ROOT%\examples\numerical_stability"
call :create_folder "%ROOT%\examples\optimization"
call :create_folder "%ROOT%\examples\preprocessing"
call :create_folder "%ROOT%\examples\regression"
call :create_folder "%ROOT%\examples\utils"
call :create_folder "%ROOT%\logs"
call :create_folder "%ROOT%\tests"
call :create_folder "%ROOT%\tests\classification"
call :create_folder "%ROOT%\tests\fixtures"
call :create_folder "%ROOT%\tests\gradient_checks"
call :create_folder "%ROOT%\tests\integration"
call :create_folder "%ROOT%\tests\numerical_stability"
call :create_folder "%ROOT%\tests\performance"
call :create_folder "%ROOT%\tests\regression"
call :create_folder "%ROOT%\tests\unit"
call :create_folder "%ROOT%\tests\unit\data"
call :create_folder "%ROOT%\tests\unit\features"
call :create_folder "%ROOT%\tests\unit\losses"
call :create_folder "%ROOT%\tests\unit\maths"
call :create_folder "%ROOT%\tests\unit\models"
call :create_folder "%ROOT%\tests\unit\optimizers"
call :create_folder "%ROOT%\tests\unit\preprocessing"
call :create_folder "%ROOT%\tests\unit\models\classification"
call :create_folder "%ROOT%\tests\unit\models\regression"
call :create_folder "%ROOT%\evaluation"
call :create_folder "%ROOT%\features"
call :create_folder "%ROOT%\inference"
call :create_folder "%ROOT%\losses"
call :create_folder "%ROOT%\maths"
call :create_folder "%ROOT%\models"
call :create_folder "%ROOT%\models\classification"
call :create_folder "%ROOT%\models\regression"
call :create_folder "%ROOT%\optimizers"
call :create_folder "%ROOT%\preprocessing"
call :create_folder "%ROOT%\training"
call :create_folder "%ROOT%\utils"

REM Create files only if they do not exist
REM Python source files (with header)
call :create_py_file "%ROOT%\main.py"

call :create_py_file "%ROOT%\config\__init__.py"
call :create_py_file "%ROOT%\config\settings.py"

call :create_py_file "%ROOT%\evaluation\__init__.py"
call :create_py_file "%ROOT%\evaluation\classification_metrics.py"
call :create_py_file "%ROOT%\evaluation\confusion_matrix.py"
call :create_py_file "%ROOT%\evaluation\regression_metrics.py"

call :create_py_file "%ROOT%\examples\__init__.py"
call :create_py_file "%ROOT%\examples\classification\__init__.py"
call :create_py_file "%ROOT%\examples\end_to_end\__init__.py"
call :create_py_file "%ROOT%\examples\end_to_end\classification_pipeline.py"
call :create_py_file "%ROOT%\examples\end_to_end\regression_pipeline.py"
call :create_py_file "%ROOT%\examples\evaluation\__init__.py"
call :create_py_file "%ROOT%\examples\numerical_stability\__init__.py"
call :create_py_file "%ROOT%\examples\numerical_stability\epsilon_effect.py"
call :create_py_file "%ROOT%\examples\numerical_stability\log_zero_demo.py"
call :create_py_file "%ROOT%\examples\numerical_stability\softmax_overflow_demo.py"
call :create_py_file "%ROOT%\examples\optimization\__init__.py"
call :create_py_file "%ROOT%\examples\preprocessing\__init__.py"
call :create_py_file "%ROOT%\examples\regression\__init__.py"
call :create_py_file "%ROOT%\examples\utils\__init__.py"
call :create_py_file "%ROOT%\examples\utils\config_usage_example.py"
call :create_py_file "%ROOT%\examples\utils\data_loader_example.py"

call :create_py_file "%ROOT%\features\__init__.py"
call :create_py_file "%ROOT%\features\bias.py"
call :create_py_file "%ROOT%\features\feature_builder.py"
call :create_py_file "%ROOT%\features\polynomial.py"

call :create_py_file "%ROOT%\inference\__init__.py"
call :create_py_file "%ROOT%\inference\predictor.py"

call :create_py_file "%ROOT%\losses\__init__.py"
call :create_py_file "%ROOT%\losses\base_loss.py"
call :create_py_file "%ROOT%\losses\binary_cross_entropy.py"
call :create_py_file "%ROOT%\losses\categorical_cross_entropy.py"
call :create_py_file "%ROOT%\losses\mse.py"

call :create_py_file "%ROOT%\maths\__init__.py"
call :create_py_file "%ROOT%\maths\linear_algebra.py"
call :create_py_file "%ROOT%\maths\numerical_stability.py"
call :create_py_file "%ROOT%\maths\probability.py"

call :create_py_file "%ROOT%\models\__init__.py"
call :create_py_file "%ROOT%\models\base_model.py"
call :create_py_file "%ROOT%\models\classification\__init__.py"
call :create_py_file "%ROOT%\models\classification\logistic_regression.py"
call :create_py_file "%ROOT%\models\classification\softmax_classifier.py"
call :create_py_file "%ROOT%\models\regression\__init__.py"
call :create_py_file "%ROOT%\models\regression\linear_regression.py"
call :create_py_file "%ROOT%\models\regression\polynomial_regression.py"

call :create_py_file "%ROOT%\optimizers\__init__.py"
call :create_py_file "%ROOT%\optimizers\base_optimizer.py"
call :create_py_file "%ROOT%\optimizers\gradient_descent.py"
call :create_py_file "%ROOT%\optimizers\mini_batch_gd.py"
call :create_py_file "%ROOT%\optimizers\stochastic_gd.py"

call :create_py_file "%ROOT%\preprocessing\__init__.py"
call :create_py_file "%ROOT%\preprocessing\encoder.py"
call :create_py_file "%ROOT%\preprocessing\imputer.py"
call :create_py_file "%ROOT%\preprocessing\scaler.py"

call :create_py_file "%ROOT%\training\__init__.py"
call :create_py_file "%ROOT%\training\callbacks.py"
call :create_py_file "%ROOT%\training\early_stopping.py"
call :create_py_file "%ROOT%\training\trainer.py"

call :create_py_file "%ROOT%\utils\__init__.py"
call :create_py_file "%ROOT%\utils\checkpoints.py"
call :create_py_file "%ROOT%\utils\logging.py"
call :create_py_file "%ROOT%\utils\validators.py"

call :create_py_file "%ROOT%\tests\classification\test_decision_boundary.py"
call :create_py_file "%ROOT%\tests\gradient_checks\test_logistic_gradients.py"
call :create_py_file "%ROOT%\tests\gradient_checks\test_regression_gradients.py"
call :create_py_file "%ROOT%\tests\gradient_checks\test_softmax_gradients.py"
call :create_py_file "%ROOT%\tests\integration\test_classification_pipeline.py"
call :create_py_file "%ROOT%\tests\integration\test_end_to_end_training.py"
call :create_py_file "%ROOT%\tests\integration\test_regression_pipeline.py"
call :create_py_file "%ROOT%\tests\numerical_stability\test_log_zero.py"
call :create_py_file "%ROOT%\tests\numerical_stability\test_overflow.py"
call :create_py_file "%ROOT%\tests\numerical_stability\test_underflow.py"
call :create_py_file "%ROOT%\tests\performance\test_convergence.py"
call :create_py_file "%ROOT%\tests\performance\test_iteration_bounds.py"
call :create_py_file "%ROOT%\tests\regression\test_known_closed_form_solution.py"
call :create_py_file "%ROOT%\tests\unit\data\test_dataset_integrity.py"
call :create_py_file "%ROOT%\tests\unit\features\test_bias_term.py"
call :create_py_file "%ROOT%\tests\unit\features\test_feature_shapes.py"
call :create_py_file "%ROOT%\tests\unit\features\test_polynomial_features.py"
call :create_py_file "%ROOT%\tests\unit\losses\test_binary_cross_entropy.py"
call :create_py_file "%ROOT%\tests\unit\losses\test_categorical_cross_entropy.py"
call :create_py_file "%ROOT%\tests\unit\losses\test_mse.py"
call :create_py_file "%ROOT%\tests\unit\maths\test_linear_algebra_ops.py"
call :create_py_file "%ROOT%\tests\unit\maths\test_sigmoid.py"
call :create_py_file "%ROOT%\tests\unit\maths\test_softmax_stability.py"
call :create_py_file "%ROOT%\tests\unit\models\classification\test_logistics_forward.py"
call :create_py_file "%ROOT%\tests\unit\models\classification\test_softmax_forward.py"
call :create_py_file "%ROOT%\tests\unit\models\regression\test_linear_regression_forward.py"
call :create_py_file "%ROOT%\tests\unit\models\regression\test_polynomial_regression_forward.py"
call :create_py_file "%ROOT%\tests\unit\optimizers\test_gradient_decent_update.py"
call :create_py_file "%ROOT%\tests\unit\optimizers\test_learning_rate_effect.py"
call :create_py_file "%ROOT%\tests\unit\optimizers\test_sgd_behaviour.py"
call :create_py_file "%ROOT%\tests\unit\preprocessing\test_missing_values.py"
call :create_py_file "%ROOT%\tests\unit\preprocessing\test_normalization.py"
call :create_py_file "%ROOT%\tests\unit\preprocessing\test_scaling.py"

REM Setup file (with header) generalized body
call :create_setup_py_file "%ROOT%\setup.py"

REM Non-Python files (empty)
call :create_file "%ROOT%\docs\design_decisions.md"
call :create_file "%ROOT%\docs\maths_derivations.md"

call :create_file "%ROOT%\logs\ml_pipeline.log"

call :create_file "%ROOT%\tests\test_contracts.md"
call :create_file "%ROOT%\tests\fixtures\linear_separate_data.md"
call :create_file "%ROOT%\tests\fixtures\non_linear_data.md"
call :create_file "%ROOT%\tests\fixtures\toy_datasets.md"

call :create_file "%ROOT%\requirements.txt"
call :create_file "%ROOT%\README.md"
call :create_file "%ROOT%\LICENSE"

echo Folder structure created (existing files and folders were preserved).
goto :main

:main
REM all calls go here
goto :eof

REM ------------- functions below -------------

REM -------------------------------------------
REM Create folders if does not exist
REM -------------------------------------------

:create_folder
if not exist "%~1" (
    mkdir "%~1"
)

REM -------------------------------------------
REM Create empty file if it does not exist
REM -------------------------------------------

:create_file
if not exist "%~1" (
    type nul > "%~1"
)

exit /b

REM -------------------------------------------
REM Create python file with GPL header
REM -------------------------------------------

:create_py_file
if exist "%~1" exit /b

set FILEPATH=%~1
set FILENAME=%~n1

(
echo # --------------------------------------------------
echo # -*- Python -*- Compatibility Header
echo #
echo # Copyright ^(C^) 2023 Developer Jarvis ^(Pen Name^)
echo #
echo # This file is part of the Log Pattern Detection Tool Library. This library is free
echo # software; you can redistribute it and/or modify it under the
echo # terms of the GNU General Public License as published by the
echo # Free Software Foundation; either version 3, or ^(at your option^)
echo # any later version.
echo #
echo # This program is distributed in the hope that it will be useful,
echo # but WITHOUT ANY WARRANTY; without even the implied warranty of
echo # MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
echo # GNU General Public License for more details.
echo #
echo # You should have received a copy of the GNU General Public License
echo # along with this program. If not, see ^<https://www.gnu.org/licenses/^>.
echo #
echo # SPDX-License-Identifier: GPL-3.0-or-later
echo #
echo # Machine Learning Pipeline ^(No Frameworks^) - Implement regression and classification manually
echo # Skills: maths, optimization, algorithms
echo #
echo # Author: Developer Jarvis ^(Pen Name^)
echo # Contact: https://github.com/DeveloperJarvis
echo #
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # %FILENAME%% MODULE
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # imports
echo # --------------------------------------------------
echo.
) > "%FILEPATH%"

exit /b


REM -------------------------------------------
REM Create setup python file with GPL header
REM -------------------------------------------

:create_setup_py_file
if exist "%~1" exit /b

set FILEPATH=%~1
set FILENAME=%~n1

(
echo # --------------------------------------------------
echo # -*- Python -*- Compatibility Header
echo #
echo # Copyright ^(C^) 2023 Developer Jarvis ^(Pen Name^)
echo #
echo # This file is part of the Machine Learning Pipeline ^(No Frameworks^) Library. This library is free
echo # software; you can redistribute it and/or modify it under the
echo # terms of the GNU General Public License as published by the
echo # Free Software Foundation; either version 3, or ^(at your option^)
echo # any later version.
echo #
echo # This program is distributed in the hope that it will be useful,
echo # but WITHOUT ANY WARRANTY; without even the implied warranty of
echo # MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
echo # GNU General Public License for more details.
echo #
echo # You should have received a copy of the GNU General Public License
echo # along with this program. If not, see ^<https://www.gnu.org/licenses/^>.
echo #
echo # SPDX-License-Identifier: GPL-3.0-or-later
echo #
echo # Machine Learning Pipeline ^(No Frameworks^) - Implement regression and classification manually
echo # Skills: maths, optimization, algorithms
echo #
echo # Author: Developer Jarvis ^(Pen Name^)
echo # Contact: https://github.com/DeveloperJarvis
echo #
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # %FILENAME%% MODULE
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # imports
echo # --------------------------------------------------
echo from setuptools import setup, find_packages
echo.
echo.
echo setup^(
echo     name="machine_learning_pipeline_no_frameworks",
echo     version="0.1.0",
echo     description="Pure Python ML pipeline for classification and regression",
echo     author="Developer Jarvis",
echo     author_email="developerjarvis@github.com",
echo     license="GPL-3.0-or-later",
echo     packages=find_packages^(
echo         exclude=^("tests*", "logs*",^)
echo     ^),
echo     python_requires=">=3.9",
echo     install_requires=[],
echo     extras_require={
echo         "dev": [
echo             "pytest",
echo             "black",
echo             "flake8",
echo             "mypy",
echo         ]
echo     },
echo     classifiers=[
echo         "Programming Language :: Python :: 3",
echo         "License :: OSI Approved :: GNU General Public License v3 or later (GPLv3+)",
echo         "Operating System :: OS Independent",
echo     ],
echo ^)
echo.
) > "%FILEPATH%"

exit /b
