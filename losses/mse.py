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
# mse MODULE
# --------------------------------------------------
"""
Mean Squared Error loss
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from .base_loss import BaseLoss


# --------------------------------------------------
# mean squared error
# --------------------------------------------------
class MeanSquaredError(BaseLoss):
    def loss(self, y_pred, y_true):
        return sum(
            (a - b) ** 2 for a, b in zip(y_pred, y_true)
        ) / len(y_true)
    
    def gradient(self, y_pred, y_true):
        n = len(y_true)
        return [(2 / n) * (a - b) 
                for a, b in zip(y_pred, y_true)]