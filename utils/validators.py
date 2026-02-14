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
# validators MODULE
# --------------------------------------------------
"""
Validation helpers for shapes, types and numerical safety
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import math


def validate_same_length(x, y):
    if len(x) != len(y):
        raise ValueError(
            f"Length mismatch: len(x)={len(x)}, "
            f"len(y)={len(y)}"
        )


def validate_non_empty(arr, name="array"):
    if len(arr) == 0:
        raise ValueError(f"{name} must not be empty")


def validate_finite(value, name="value"):
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite, got "
                         f"{value}")


def validate_learning_rate(lr: float):
    if lr <= 0:
        raise ValueError("Learning rate must be positive")
