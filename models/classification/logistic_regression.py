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
# logistic_regression MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from models.base_model import BaseModel
from maths.probability import sigmoid
from utils.validators import validate_same_length
from losses.binary_cross_entropy import BinaryCrossEntropy


# --------------------------------------------------
# logistic regression
# --------------------------------------------------
class LogisticRegression(BaseModel):
    def __init__(self, weights):
        # Automatic weight initialization
        self.weights = weights

    def forward(self, X):
        return [
            sigmoid(sum(w * x 
                        for w, x in zip(self.weights, row)))
            for row in X
        ]
    
    # Now gradients receives grad_loss
    def gradients(self, X, y_or_grad):
        """
        Supports:
        - gradients(X, y)   (for tests)
        - gradients(X, grad_loss)   (for Trainer)
        """
        preds = self.forward(X)        
        n = len(X)

        if len(y_or_grad) == n:
            grad_loss = [(p - t)
                         for p, t in zip(preds, y_or_grad)]
        else:
            grad_loss = y_or_grad
        
        grads = [0.0] * len(self.weights)

        for row, g in zip(X, grad_loss):
            for i in range(len(self.weights)):
                grads[i] += (g) * row[i]
        
        return [g / n for g in grads]

    def predict(self, X):
        return [
            1 if p >= 0.5 else 0 for p in self.forward(X)
        ]
    
    def loss(self, X, y):
        preds = self.forward(X)
        return BinaryCrossEntropy().loss(preds, y)
