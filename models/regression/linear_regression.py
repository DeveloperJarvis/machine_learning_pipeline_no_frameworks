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
# linear_regression MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from models.base_model import BaseModel


# --------------------------------------------------
# linear regression
# --------------------------------------------------
class LinearRegression(BaseModel):
    def __init__(self, weights):
        self.weights = weights
    
    def forward(self, X):
        return [
            sum(w * x for w, x in zip(self.weights, row))
                for row in X
        ]
    
    def gradients(self, X, grad_loss):
        """
        grad_loss = dL/dy_hat
        """
        # y_hat = self.forward(X)
        n = len(X)
        grads = [0.0] * len(self.weights)
        # for row, p, t in zip(X, y_hat, grad_loss):
        for row, g in zip(X, grad_loss):
            for i in range(len(self.weights)):
                # grads[i] += 2 * (p - t) * row[i]
                grads[i] += g * row[i]
                # grads[i] /= n
        # return grads
        return [g / n for g in grads]
    
    def predict(self, X):
        return self.forward(X)
