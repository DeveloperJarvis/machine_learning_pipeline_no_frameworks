# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Log Pattern Detection Tool Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Machine Learning Pipeline (No Frameworks) - Implement regression and classification manually
# Skills: math, optimization, algorithms
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# settings MODULE
# --------------------------------------------------
"""
Global configuration settings for ML pipeline
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from dataclasses import dataclass
import os
import random


# --------------------------------------------------
# settings
# --------------------------------------------------
@dataclass(frozen=True)
class Settings:
    """
    Immutable configuration object
    """

    # Environment
    MODE: str = os.getenv("ML_PIPELINE_MODE", "development")

    # Reproducibility
    RANDOM_SEED: int = int(os.getenv("ML_RANDOM_SEED", "42"))

    # Training defaults
    DEFAULT_LEARNING_RATE: float = 0.01
    DEFAULT_EPOCHS: int = 1000
    CONVERGENCE_EPSILON: float = 1e-8

    # Numerical stability
    EPSILON: float = 1e-12

    # Logging
    LOG_LEVEL: str = os.getenv("ML_LOG_LEVEL", "INFO")
    BASE_DIR: str = os.getenv("BASE_DIR", 
                              os.path.join(
                                  os.path.dirname(
                                      os.path.abspath(__file__)
                                  )
                                  ,
                                  "..",
                                  ".."
                              ))
    LOG_DIR: str = os.getenv("LOG_DIR", 
                             os.path.join(BASE_DIR, "logs")
                             )
    LOG_FILE: str = os.getenv("LOG_FILE", 
                              os.path.join(
                                  LOG_DIR,
                                  "ml_pipeline.log"
                              ))
    LOG_FORMAT: str = "[%(asctime)s] [%(levelname)s] %(name)s: %(message)s"

    def __post_init__(self):
        random.seed(self.RANDOM_SEED)
