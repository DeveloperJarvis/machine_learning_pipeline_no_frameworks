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
# categorical_cross_entropy MODULE
# --------------------------------------------------
"""
Categorical cross-entropy loss
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from math import log
from .base_loss import BaseLoss


# --------------------------------------------------
# categorical cross-entropy
# --------------------------------------------------
class CategoricalCrossEntropy(BaseLoss):
    def __init__(self, eps=1e-12):
        self.eps = eps
    
    def loss(self, y_pred, y_true):
        # Handle flat input
        if isinstance(y_pred[0], float):
            y_pred = [y_pred]
            y_true = [[1 if i == y_true[0] else 0
                       for i in range(len(y_pred[0]))]]

        total = 0.0
        for p_vec, y_vec in zip(y_pred, y_true):
            for p, y in zip(p_vec, y_vec):
                p = min(max(p, self.eps), 1 - self.eps)
                total += -y * log(p)

        return total / len(y_true)
    
    def gradient(self, y_pred, y_true):
        grads = []
        for p_vec, y_vec in zip(y_pred, y_true):
            grads.append([p - y 
                          for p, y in zip(p_vec, y_vec)])
        return grads
