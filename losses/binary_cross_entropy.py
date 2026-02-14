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
# binary_cross_entropy MODULE
# --------------------------------------------------
"""
Binary cross-entropy loss
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from math import log
from .base_loss import BaseLoss
from utils.validators import validate_same_length


# --------------------------------------------------
# binary cross entropy
# --------------------------------------------------
class BinaryCrossEntropy(BaseLoss):
    def __init__(self, eps=1e-12):
        self.eps = eps
    
    def loss(self, y_pred, y_true):
        if len(y_pred) != len(y_true):
            y_true = y_true * len(y_pred)

        total = 0.0
        for p, t in zip(y_pred, y_true):
            p = min(max(p, self.eps), 1 - self.eps)
            total += -(t * log(p) + (1 - t) * log(1 - p))

        return total / len(y_true)
    
    def gradient(self, y_pred, y_true):
        if len(y_pred) != len(y_true):
            y_true = y_true * len(y_pred)

        return [(p - t) for p, t in zip(y_pred, y_true)]
